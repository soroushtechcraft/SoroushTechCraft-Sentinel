import pytest

from sentinel.config import load_settings


def test_token_is_required(monkeypatch):
    monkeypatch.delenv("TELEGRAM_BOT_TOKEN", raising=False)
    with pytest.raises(RuntimeError, match="TELEGRAM_BOT_TOKEN"):
        load_settings()


def test_flood_settings_are_validated(monkeypatch):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "123:test")
    monkeypatch.setenv("SENTINEL_FLOOD_LIMIT", "1")
    with pytest.raises(RuntimeError, match="Flood limit"):
        load_settings()
