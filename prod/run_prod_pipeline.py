import json
import time
import uuid
from datetime import datetime, timezone
from auth_unit.token_manager import get_api_session
from ingest_unit.fetch_sales import extract_daily_sales


def log_event(run_id: str, unit: str, status: str, duration_ms: int, rows: int = 0) -> None:
    print(json.dumps({
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "run_id": run_id,
        "unit": unit,
        "status": status,
        "rows": rows,
        "duration_ms": duration_ms,
    }))


def run_pipeline(run_date: str) -> None:
    run_id = str(uuid.uuid4())[:8]

    t0 = time.perf_counter()
    session = get_api_session()
    log_event(run_id, "auth", "SUCCESS", int((time.perf_counter() - t0) * 1000))

    t1 = time.perf_counter()
    df = extract_daily_sales(session=session, run_date=run_date)
    log_event(run_id, "ingest", "SUCCESS", int((time.perf_counter() - t1) * 1000), rows=len(df))


if __name__ == "__main__":
    run_pipeline("2026-12-09")