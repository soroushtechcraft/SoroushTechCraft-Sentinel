from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True, slots=True)
class Settings:
    bot_token: str
    database_path: Path
    log_level: str
    flood_limit: int
    flood_window: float


def load_settings() -> Settings:
    load_dotenv()
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    if not token or token == "replace-with-your-bot-token":
        raise RuntimeError("Set TELEGRAM_BOT_TOKEN in your .env file.")
    try:
        limit = int(os.getenv("SENTINEL_FLOOD_LIMIT", "6"))
        window = float(os.getenv("SENTINEL_FLOOD_WINDOW", "8"))
    except ValueError as exc:
        raise RuntimeError("Flood settings must be numeric.") from exc
    if limit < 2 or window <= 0:
        raise RuntimeError("Flood limit must be >= 2 and window must be > 0.")
    return Settings(
        token,
        Path(os.getenv("SENTINEL_DB_PATH", "data/sentinel.db")),
        os.getenv("SENTINEL_LOG_LEVEL", "INFO").upper(),
        limit,
        window,
    )
