from __future__ import annotations

from pathlib import Path

import aiosqlite


class Database:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.connection: aiosqlite.Connection | None = None

    async def connect(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = await aiosqlite.connect(self.path)
        self.connection.row_factory = aiosqlite.Row
        await self.connection.execute("PRAGMA journal_mode=WAL")
        await self.connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS groups (
                chat_id INTEGER PRIMARY KEY,
                title TEXT NOT NULL DEFAULT '',
                rules TEXT NOT NULL DEFAULT 'Be respectful and follow Telegram rules.',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS warnings (
                chat_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                count INTEGER NOT NULL DEFAULT 0,
                PRIMARY KEY(chat_id, user_id)
            );
            CREATE TABLE IF NOT EXISTS audit_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                chat_id INTEGER NOT NULL,
                actor_id INTEGER NOT NULL,
                target_id INTEGER,
                action TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            """
        )
        await self.connection.commit()

    def db(self) -> aiosqlite.Connection:
        if self.connection is None:
            raise RuntimeError("Database is not connected.")
        return self.connection

    async def close(self) -> None:
        if self.connection is not None:
            await self.connection.close()
            self.connection = None

    async def ensure_group(self, chat_id: int, title: str) -> None:
        await self.db().execute(
            "INSERT INTO groups(chat_id,title) VALUES(?,?) "
            "ON CONFLICT(chat_id) DO UPDATE SET title=excluded.title",
            (chat_id, title),
        )
        await self.db().commit()

    async def get_group(self, chat_id: int):
        async with self.db().execute("SELECT * FROM groups WHERE chat_id=?", (chat_id,)) as cur:
            return await cur.fetchone()

    async def set_rules(self, chat_id: int, rules: str) -> None:
        await self.db().execute("UPDATE groups SET rules=? WHERE chat_id=?", (rules, chat_id))
        await self.db().commit()

    async def add_warning(self, chat_id: int, user_id: int) -> int:
        await self.db().execute(
            "INSERT INTO warnings(chat_id,user_id,count) VALUES(?,?,1) "
            "ON CONFLICT(chat_id,user_id) DO UPDATE SET count=count+1",
            (chat_id, user_id),
        )
        async with self.db().execute(
            "SELECT count FROM warnings WHERE chat_id=? AND user_id=?", (chat_id, user_id)
        ) as cur:
            row = await cur.fetchone()
        await self.db().commit()
        return int(row["count"])

    async def remove_warning(self, chat_id: int, user_id: int) -> int:
        await self.db().execute(
            "UPDATE warnings SET count=MAX(0,count-1) WHERE chat_id=? AND user_id=?",
            (chat_id, user_id),
        )
        async with self.db().execute(
            "SELECT count FROM warnings WHERE chat_id=? AND user_id=?", (chat_id, user_id)
        ) as cur:
            row = await cur.fetchone()
        await self.db().commit()
        return int(row["count"]) if row else 0

    async def log_action(
        self, chat_id: int, actor_id: int, target_id: int | None, action: str
    ) -> None:
        await self.db().execute(
            "INSERT INTO audit_log(chat_id,actor_id,target_id,action) VALUES(?,?,?,?)",
            (chat_id, actor_id, target_id, action),
        )
        await self.db().commit()
