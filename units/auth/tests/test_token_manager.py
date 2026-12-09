import pytest
from auth_unit.token_manager import get_api_session


def test_valid_session(monkeypatch):
    monkeypatch.setenv("SOURCE_API_KEY", "prod_key_9999")
    res = get_api_session()
    assert res["status"] == "authenticated"
    assert res["token"] == "bearer_9999"


def test_invalid_session(monkeypatch):
    monkeypatch.setenv("SOURCE_API_KEY", "12")
    with pytest.raises(ValueError):
        get_api_session()