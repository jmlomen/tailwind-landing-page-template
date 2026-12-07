import math
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from typing import Any, TypedDict


class GoldEvent(TypedDict):
    event_id: str
    event_type: str
    event_timestamp: str
    event_date: str
    store_id: str
    product_id: str
    quantity: int
    amount: float


def build_gold_records(records: list[dict[str, Any]]) -> list[GoldEvent]:
    gold_records: list[GoldEvent] = []

    for line_number, record in enumerate(records, start=1):
        required_strings = (
            "event_id",
            "event_type",
            "timestamp",
            "store_id",
            "product_id",
        )
        for field in required_strings:
            if not isinstance(record.get(field), str) or not record[field].strip():
                raise ValueError(f"Expected a non-empty {field} at line {line_number}")

        try:
            event_timestamp = datetime.fromisoformat(
                record["timestamp"].replace("Z", "+00:00")
            )
        except ValueError as error:
            raise ValueError(
                f"Invalid timestamp at line {line_number}: {record['timestamp']}"
            ) from error

        if event_timestamp.tzinfo is not None:
            event_timestamp = event_timestamp.astimezone(timezone.utc)
            timestamp_value = event_timestamp.isoformat(timespec="seconds").replace(
                "+00:00", "Z"
            )
        else:
            timestamp_value = event_timestamp.isoformat(timespec="seconds")

        quantity = record.get("quantity")
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            raise ValueError(f"Expected a positive integer quantity at line {line_number}")

        amount_value = record.get("amount")
        if isinstance(amount_value, bool) or not isinstance(
            amount_value, (int, float, str)
        ):
            raise ValueError(f"Expected a numeric amount at line {line_number}")
        try:
            amount = Decimal(str(amount_value))
        except InvalidOperation as error:
            raise ValueError(f"Invalid amount at line {line_number}") from error
        if not amount.is_finite() or amount < 0:
            raise ValueError(f"Expected a finite non-negative amount at line {line_number}")
        try:
            normalized_amount = float(amount.quantize(Decimal("0.01")))
        except InvalidOperation as error:
            raise ValueError(f"Invalid amount at line {line_number}") from error
        if not math.isfinite(normalized_amount):
            raise ValueError(f"Invalid amount at line {line_number}")

        gold_records.append(
            {
                "event_id": record["event_id"].strip(),
                "event_type": record["event_type"].strip(),
                "event_timestamp": timestamp_value,
                "event_date": event_timestamp.date().isoformat(),
                "store_id": record["store_id"].strip(),
                "product_id": record["product_id"].strip(),
                "quantity": quantity,
                "amount": normalized_amount,
            }
        )

    return gold_records
