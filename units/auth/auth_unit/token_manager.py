import os
from datetime import datetime, timezone


def get_api_session() -> dict:
    api_key = os.getenv("SOURCE_API_KEY", "dev-local-key-123")
    if len(api_key) < 6:
        raise ValueError("Invalid SOURCE_API_KEY")
    return {
        "token": f"bearer_{api_key[-4:]}",
        "issued_at": datetime.now(timezone.utc).isoformat(),
        "status": "authenticated",
    }