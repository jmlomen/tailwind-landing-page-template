import pytest

from skinkandy_gold import build_gold_records


def test_build_gold_records_normalizes_event_fields_for_sql():
    records = [
        {
            "event_id": " sale-1 ",
            "event_type": "sale",
            "timestamp": "2025-03-23T21:10:05+10:00",
            "store_id": "BRI001",
            "product_id": "RING001",
            "quantity": 3,
            "amount": 64,
            "source_metadata": {"ignored": True},
        }
    ]

    assert build_gold_records(records) == [
        {
            "event_id": "sale-1",
            "event_type": "sale",
            "event_timestamp": "2025-03-23T11:10:05Z",
            "event_date": "2025-03-23",
            "store_id": "BRI001",
            "product_id": "RING001",
            "quantity": 3,
            "amount": 64.0,
        }
    ]


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("timestamp", "not-a-timestamp"),
        ("quantity", 0),
        ("amount", float("nan")),
    ],
)
def test_build_gold_records_rejects_invalid_values(field, value):
    record = {
        "event_id": "sale-1",
        "event_type": "sale",
        "timestamp": "2025-03-23T21:10:05",
        "store_id": "BRI001",
        "product_id": "RING001",
        "quantity": 1,
        "amount": 64,
    }
    record[field] = value

    with pytest.raises(ValueError, match="line 1"):
        build_gold_records([record])
