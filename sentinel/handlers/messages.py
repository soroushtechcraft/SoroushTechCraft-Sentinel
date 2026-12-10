from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone

from telegram import ChatPermissions, Update
from telegram.constants import ChatMemberStatus, ChatType
from telegram.error import TelegramError
from telegram.ext import ContextTypes

from sentinel.services.flood import FloodGuard

logger = logging.getLogger(__name__)


async def flood_check(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message, chat, user = update.effective_message, update.effective_chat, update.effective_user
    if message is None or chat is None or user is None or chat.type == ChatType.PRIVATE:
        return
    guard: FloodGuard = context.application.bot_data["flood_guard"]
    if not guard.is_flood(chat.id, user.id):
        return
    try:
        member = await context.bot.get_chat_member(chat.id, user.id)
        if member.status in (ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.OWNER):
            return
        await message.delete()
        await context.bot.restrict_chat_member(
            chat.id, user.id, permissions=ChatPermissions(can_send_messages=False),
            until_date=datetime.now(timezone.utc) + timedelta(minutes=1),
        )
        logger.info("Flood protection applied in chat %s", chat.id)
    except TelegramError:
        logger.warning("Flood protection action failed in chat %s", chat.id, exc_info=True)
