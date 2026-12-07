from collections.abc import Iterator

import pytest

from repositories.skinkandy_sales_repository import SkinkandySalesRepository


class FakeS3Body:
    def __init__(self, lines: list[bytes]) -> None:
        self._lines = lines

    def iter_lines(self) -> Iterator[bytes]:
        return iter(self._lines)


class FakeS3Client:
    def __init__(self, lines: list[bytes]) -> None:
        self._body = FakeS3Body(lines)
        self.request: dict[str, str] | None = None

    def get_object(self, *, Bucket: str, Key: str) -> dict[str, FakeS3Body]:
        self.request = {"Bucket": Bucket, "Key": Key}
        return {"Body": self._body}


def test_get_all_reads_json_lines_from_configured_s3_object():
    client = FakeS3Client(
        [
            b'{"event_id":"sale-1","amount":42}',
            b"",
            b'{"event_id":"sale-2","amount":18}',
        ]
    )
    repository = SkinkandySalesRepository(
        s3_client=client,
        bucket="test-bucket",
        key="test/sales.jsonl",
    )

    records = repository.get_all()

    assert records == [
        {"event_id": "sale-1", "amount": 42},
        {"event_id": "sale-2", "amount": 18},
    ]
    assert client.request == {"Bucket": "test-bucket", "Key": "test/sales.jsonl"}


@pytest.mark.parametrize("line", [b"not-json", b"[]"])
def test_get_all_rejects_invalid_jsonl_records(line: bytes):
    repository = SkinkandySalesRepository(
        s3_client=FakeS3Client([line]),
        bucket="test-bucket",
        key="test/sales.jsonl",
    )

    with pytest.raises(ValueError, match="line 1"):
        repository.get_all()
