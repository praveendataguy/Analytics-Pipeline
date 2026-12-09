import pandas as pd


def extract_daily_sales(session: dict, run_date: str) -> pd.DataFrame:
    if session.get("status") != "authenticated":
        raise PermissionError("Unauthenticated session")

    return pd.DataFrame([
        {"order_id": 101, "order_date": run_date, "region": "South", "amount": 12500.0},
        {"order_id": 102, "order_date": run_date, "region": "West", "amount": 8400.0},
    ])