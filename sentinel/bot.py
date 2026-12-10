from __future__ import annotations

import logging

from telegram import BotCommand
from telegram.ext import Application, CommandHandler, MessageHandler, filters

from sentinel.config import load_settings
from sentinel.handlers.commands import COMMANDS
from sentinel.handlers.messages import flood_check
from sentinel.services.flood import FloodGuard
from sentinel.storage.database import Database


def build_application(
    token: str, db: Database, flood_limit: int, flood_window: float
) -> Application:
    app = Application.builder().token(token).build()
    app.bot_data["db"] = db
    app.bot_data["flood_guard"] = FloodGuard(flood_limit, flood_window)
    for name, callback in COMMANDS.items():
        app.add_handler(CommandHandler(name, callback))
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, flood_check), group=10)
    return app


async def initialize(app: Application) -> None:
    db: Database = app.bot_data["db"]
    await db.connect()
    await app.bot.set_my_commands([
        BotCommand("start", "Start Sentinel"),
        BotCommand("help", "Show help"),
        BotCommand("setup", "Initialize group"),
        BotCommand("status", "Show group status"),
        BotCommand("rules", "Show group rules"),
        BotCommand("warn", "Warn replied-to member"),
        BotCommand("mute", "Mute replied-to member"),
        BotCommand("ban", "Ban replied-to member"),
    ])


async def shutdown(app: Application) -> None:
    db: Database = app.bot_data["db"]
    await db.close()


def main() -> None:
    settings = load_settings()
    logging.basicConfig(
        level=getattr(logging, settings.log_level, logging.INFO),
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    app = build_application(
        settings.bot_token, Database(settings.database_path),
        settings.flood_limit, settings.flood_window,
    )
    app.post_init = initialize
    app.post_shutdown = shutdown
    app.run_polling(allowed_updates=["message", "my_chat_member"])


if __name__ == "__main__":
    main()
