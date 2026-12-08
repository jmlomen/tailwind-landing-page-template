from collections.abc import Iterator

import pytest

import gold_events


class FakeS3Body:
    def iter_lines(self) -> Iterator[bytes]:
        return iter(
            [
                b'{"event_id":"sale-1","event_type":"sale","timestamp":"2025-03-23T21:10:05",'
                b'"store_id":"BRI001","product_id":"RING001","quantity":3,"amount":64}'
            ]
        )


class FakeS3Client:
    def __init__(self) -> None:
        self.get_request: dict[str, str] | None = None
        self.put_request: dict[str, object] | None = None

    def get_object(self, *, Bucket: str, Key: str) -> dict[str, FakeS3Body]:
        self.get_request = {"Bucket": Bucket, "Key": Key}
        return {"Body": FakeS3Body()}

    def put_object(self, **request: object) -> None:
        self.put_request = request


def test_handler_transforms_bronze_s3_event_to_gold(monkeypatch):
    s3_client = FakeS3Client()
    monkeypatch.setattr(gold_events.boto3, "client", lambda service: s3_client)
    monkeypatch.setenv("SKINKANDY_GOLD_BUCKET", "gold-bucket")

    result = gold_events.handler(
        {
            "Records": [
                {
                    "s3": {
                        "bucket": {"name": "bronze-bucket"},
                        "object": {"key": "skinkandy-test-data/bronze/latest/sales.jsonl"},
                    }
                }
            ]
        },
        None,
    )

    assert result == {"status": "ok", "processed_count": 1}
    assert s3_client.get_request == {
        "Bucket": "bronze-bucket",
        "Key": "skinkandy-test-data/bronze/latest/sales.jsonl",
    }
    assert s3_client.put_request is not None
    assert s3_client.put_request["Bucket"] == "gold-bucket"
    assert s3_client.put_request["Key"] == gold_events.GOLD_KEY
    assert b'"event_date": "2025-03-23"' in s3_client.put_request["Body"]


def test_handler_rejects_non_bronze_s3_objects(monkeypatch):
    monkeypatch.setattr(
        gold_events.boto3,
        "client",
        lambda service: pytest.fail("S3 client must not be used for unexpected keys"),
    )

    with pytest.raises(ValueError, match="Unexpected S3 object key"):
        gold_events.handler(
            {
                "Records": [
                    {
                        "s3": {
                            "bucket": {"name": "bronze-bucket"},
                            "object": {"key": "skinkandy-test-data/gold/events.jsonl"},
                        }
                    }
                ]
            },
            None,
        )
