import json
import os
from collections.abc import Iterator
from typing import Any, Protocol, TypedDict

import boto3


DEFAULT_BUCKET = "tailwind-landing-page-skinkandy-data-715831355634"
DEFAULT_KEY = "skinkandy-test-data/bronze/latest/sales.jsonl"
DEFAULT_REGION = "ap-southeast-2"


class S3ObjectBody(Protocol):
    def iter_lines(self) -> Iterator[bytes]: ...


class S3ObjectResponse(TypedDict):
    Body: S3ObjectBody


class S3Client(Protocol):
    def get_object(self, *, Bucket: str, Key: str) -> S3ObjectResponse: ...


class SkinkandySalesRepository:
    def __init__(
        self,
        s3_client: S3Client | None = None,
        bucket: str | None = None,
        key: str | None = None,
    ) -> None:
        self._bucket = bucket or os.getenv("SKINKANDY_DATA_BUCKET", DEFAULT_BUCKET)
        self._key = key or os.getenv("SKINKANDY_DATA_KEY", DEFAULT_KEY)
        self._s3_client = (
            s3_client
            if s3_client is not None
            else boto3.client(
                "s3",
                region_name=os.getenv("AWS_REGION", DEFAULT_REGION),
            )
        )

    def get_all(self) -> list[dict[str, Any]]:
        response = self._s3_client.get_object(Bucket=self._bucket, Key=self._key)
        records: list[dict[str, Any]] = []

        for line_number, line in enumerate(response["Body"].iter_lines(), start=1):
            if not line:
                continue

            try:
                record = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(
                    f"Invalid JSON at line {line_number} in "
                    f"s3://{self._bucket}/{self._key}"
                ) from error

            if not isinstance(record, dict):
                raise ValueError(
                    f"Expected a JSON object at line {line_number} in "
                    f"s3://{self._bucket}/{self._key}"
                )

            records.append(record)

        return records
