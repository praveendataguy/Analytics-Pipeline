import pytest
from ingest_unit.fetch_sales import extract_daily_sales


def test_extract_sales_ok():
    df = extract_daily_sales({"status": "authenticated"}, "2026-12-09")
    assert len(df) == 2
    assert list(df.columns) == ["order_id", "order_date", "region", "amount"]


def test_extract_sales_denied():
    with pytest.raises(PermissionError):
        extract_daily_sales({"status": "expired"}, "2026-12-09")