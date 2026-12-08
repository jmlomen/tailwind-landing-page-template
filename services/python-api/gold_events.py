import json
import os
from typing import Any
from urllib.parse import unquote_plus

import boto3

from skinkandy_gold import build_gold_records


BRONZE_PREFIX = "skinkandy-test-data/bronze/latest/"
GOLD_KEY = "skinkandy-test-data/gold/latest/events.jsonl"


def handler(event: dict[str, Any], context: Any) -> dict[str, int | str]:
    if event.get("Event") == "s3:TestEvent":
        return {"status": "ignored_test_event"}

    records = event.get("Records")
    if not isinstance(records, list) or not records:
        raise ValueError("Expected S3 object records in the event")

    object_refs: list[tuple[str, str]] = []
    for event_record in records:
        bucket_name = event_record["s3"]["bucket"]["name"]
        object_key = unquote_plus(event_record["s3"]["object"]["key"])
        if not object_key.startswith(BRONZE_PREFIX) or not object_key.endswith(
            ".jsonl"
        ):
            raise ValueError(f"Unexpected S3 object key: {object_key}")
        object_refs.append((bucket_name, object_key))

    s3_client = boto3.client("s3")
    processed_count = 0
    for bucket_name, object_key in object_refs:
        response = s3_client.get_object(Bucket=bucket_name, Key=object_key)
        bronze_records = []
        for line_number, line in enumerate(response["Body"].iter_lines(), start=1):
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(
                    f"Invalid JSON at line {line_number} in "
                    f"s3://{bucket_name}/{object_key}"
                ) from error
            if not isinstance(record, dict):
                raise ValueError(
                    f"Expected a JSON object at line {line_number} in "
                    f"s3://{bucket_name}/{object_key}"
                )
            bronze_records.append(record)

        gold_records = build_gold_records(bronze_records)
        gold_body = "".join(
            f"{json.dumps(record, allow_nan=False)}\n" for record in gold_records
        ).encode("utf-8")
        gold_bucket = os.getenv("SKINKANDY_GOLD_BUCKET", bucket_name)
        s3_client.put_object(
            Bucket=gold_bucket,
            Key=GOLD_KEY,
            Body=gold_body,
            ContentType="application/x-ndjson",
        )
        processed_count += len(gold_records)
        print(
            f"Processed {len(gold_records)} Gold events from "
            f"s3://{bucket_name}/{object_key}"
        )

    return {"status": "ok", "processed_count": processed_count}
