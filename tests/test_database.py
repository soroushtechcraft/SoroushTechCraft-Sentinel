from pathlib import Path

import pytest

from sentinel.storage.database import Database


@pytest.mark.asyncio
async def test_group_warnings_and_audit(tmp_path: Path):
    db = Database(tmp_path / "test.db")
    await db.connect()
    try:
        await db.ensure_group(-1001, "Demo")
        assert (await db.get_group(-1001))["title"] == "Demo"
        await db.set_rules(-1001, "Be kind")
        assert (await db.get_group(-1001))["rules"] == "Be kind"
        assert await db.add_warning(-1001, 5) == 1
        assert await db.add_warning(-1001, 5) == 2
        assert await db.remove_warning(-1001, 5) == 1
        await db.log_action(-1001, 9, 5, "warn")
    finally:
        await db.close()


@pytest.mark.asyncio
async def test_database_requires_connection(tmp_path: Path):
    db = Database(tmp_path / "missing.db")
    with pytest.raises(RuntimeError, match="not connected"):
        await db.get_group(1)
