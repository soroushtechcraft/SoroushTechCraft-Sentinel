from __future__ import annotations

from datetime import UTC, datetime, timedelta

from telegram import ChatPermissions, Update
from telegram.constants import ChatMemberStatus, ChatType
from telegram.error import TelegramError
from telegram.ext import ContextTypes

from sentinel.storage.database import Database


def db(context: ContextTypes.DEFAULT_TYPE) -> Database:
    return context.application.bot_data["db"]


async def admin(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    chat, user, message = update.effective_chat, update.effective_user, update.effective_message
    if chat is None or user is None or message is None or chat.type == ChatType.PRIVATE:
        if message:
            await message.reply_text("Use this command inside a group.")
        return False
    member = await context.bot.get_chat_member(chat.id, user.id)
    if member.status not in (ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.OWNER):
        await message.reply_text("Only group administrators can use this command.")
        return False
    return True


async def target(update: Update, context: ContextTypes.DEFAULT_TYPE) -> tuple[int, str]:
    message, chat, actor = update.effective_message, update.effective_chat, update.effective_user
    if message is None or chat is None or actor is None or message.reply_to_message is None:
        raise ValueError("Reply to the target member's message.")
    user = message.reply_to_message.from_user
    if user is None or user.is_bot or user.id == actor.id:
        raise ValueError("This user cannot be moderated.")
    member = await context.bot.get_chat_member(chat.id, user.id)
    if member.status in (ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.OWNER):
        raise ValueError("Administrators and the group owner cannot be targeted.")
    return user.id, user.full_name


async def log(context, chat_id: int, actor_id: int, target_id: int | None, action: str) -> None:
    await db(context).log_action(chat_id, actor_id, target_id, action)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "Welcome to SoroushTechCraft Sentinel. Add me to a group, promote me with required "
        "permissions, then run /setup. Use /help for commands."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "/setup /status /rules /setrules TEXT\n"
        "Reply commands: /warn /unwarn /mute [10m] /unmute /ban\n"
        "/unban USER_ID /purge [1-100]"
    )


async def setup(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await admin(update, context):
        return
    chat = update.effective_chat
    await db(context).ensure_group(chat.id, chat.title or "")
    await update.effective_message.reply_text("Sentinel initialized for this group.")


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await admin(update, context):
        return
    group = await db(context).get_group(update.effective_chat.id)
    if group is None:
        await update.effective_message.reply_text("Run /setup first.")
        return
    await update.effective_message.reply_text(
        f"Sentinel active\nGroup: {group['title']}\nFlood protection: enabled"
    )


async def rules(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    group = await db(context).get_group(update.effective_chat.id)
    await update.effective_message.reply_text(
        f"Group rules:\n{group['rules']}" if group else "An administrator must run /setup first."
    )


async def setrules(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await admin(update, context):
        return
    text = " ".join(context.args).strip()
    if not text or len(text) > 3500:
        await update.effective_message.reply_text(
            "Usage: /setrules Your group rules (max 3500 chars)."
        )
        return
    chat = update.effective_chat
    await db(context).ensure_group(chat.id, chat.title or "")
    await db(context).set_rules(chat.id, text)
    await log(context, chat.id, update.effective_user.id, None, "set_rules")
    await update.effective_message.reply_text("Rules updated.")


async def warn(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await admin(update, context):
        return
    try:
        user_id, name = await target(update, context)
    except ValueError as exc:
        await update.effective_message.reply_text(str(exc))
        return
    count = await db(context).add_warning(update.effective_chat.id, user_id)
    await log(context, update.effective_chat.id, update.effective_user.id, user_id, "warn")
    await update.effective_message.reply_text(f"{name} warned. Total warnings: {count}.")


async def unwarn(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await admin(update, context):
        return
    try:
        user_id, name = await target(update, context)
    except ValueError as exc:
        await update.effective_message.reply_text(str(exc))
        return
    count = await db(context).remove_warning(update.effective_chat.id, user_id)
    await log(context, update.effective_chat.id, update.effective_user.id, user_id, "unwarn")
    await update.effective_message.reply_text(f"One warning removed from {name}. Current: {count}.")


def duration(value: str) -> timedelta:
    if not value:
        return timedelta(minutes=10)
    units = {"s": 1, "m": 60, "h": 3600, "d": 86400}
    try:
        amount, unit = int(value[:-1]), value[-1].lower()
    except (ValueError, IndexError) as exc:
        raise ValueError("Use duration like 30s, 15m, 2h or 1d.") from exc
    if amount <= 0 or unit not in units or amount * units.get(unit, 0) > 30 * 86400:
        raise ValueError("Duration must be positive and no longer than 30 days.")
    return timedelta(seconds=amount * units[unit])


async def mute(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await admin(update, context):
        return
    try:
        user_id, name = await target(update, context)
        period = duration(context.args[0] if context.args else "")
        await context.bot.restrict_chat_member(
            update.effective_chat.id, user_id,
            permissions=ChatPermissions(can_send_messages=False),
            until_date=datetime.now(UTC) + period,
        )
    except ValueError as exc:
        await update.effective_message.reply_text(str(exc))
        return
    except TelegramError:
        await update.effective_message.reply_text(
            "Telegram rejected the mute. Check bot permissions."
        )
        return
    await log(context, update.effective_chat.id, update.effective_user.id, user_id, "mute")
    await update.effective_message.reply_text(f"{name} muted for {period}.")


async def unmute(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await admin(update, context):
        return
    try:
        user_id, name = await target(update, context)
        await context.bot.restrict_chat_member(
            update.effective_chat.id, user_id,
            permissions=ChatPermissions(can_send_messages=True, can_send_audios=True,
                can_send_documents=True, can_send_photos=True, can_send_videos=True,
                can_send_video_notes=True, can_send_voice_notes=True, can_send_polls=True,
                can_send_other_messages=True, can_add_web_page_previews=True),
        )
    except ValueError as exc:
        await update.effective_message.reply_text(str(exc))
        return
    except TelegramError:
        await update.effective_message.reply_text(
            "Telegram rejected the unmute. Check bot permissions."
        )
        return
    await log(context, update.effective_chat.id, update.effective_user.id, user_id, "unmute")
    await update.effective_message.reply_text(f"{name} can send messages again.")


async def ban(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await admin(update, context):
        return
    try:
        user_id, name = await target(update, context)
        await context.bot.ban_chat_member(update.effective_chat.id, user_id)
    except ValueError as exc:
        await update.effective_message.reply_text(str(exc))
        return
    except TelegramError:
        await update.effective_message.reply_text(
            "Telegram rejected the ban. Check bot permissions."
        )
        return
    await log(context, update.effective_chat.id, update.effective_user.id, user_id, "ban")
    await update.effective_message.reply_text(f"{name} banned.")


async def unban(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await admin(update, context):
        return
    if not context.args or not context.args[0].isdigit():
        await update.effective_message.reply_text("Usage: /unban USER_ID")
        return
    user_id = int(context.args[0])
    try:
        await context.bot.unban_chat_member(update.effective_chat.id, user_id, only_if_banned=True)
    except TelegramError:
        await update.effective_message.reply_text("Telegram rejected the unban.")
        return
    await log(context, update.effective_chat.id, update.effective_user.id, user_id, "unban")
    await update.effective_message.reply_text(f"User {user_id} unbanned.")


async def purge(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not await admin(update, context):
        return
    message = update.effective_message
    if message.reply_to_message is None:
        await message.reply_text("Reply to the newest message to delete: /purge [count].")
        return
    try:
        count = int(context.args[0]) if context.args else 1
    except ValueError:
        count = 0
    if not 1 <= count <= 100:
        await message.reply_text("Count must be between 1 and 100.")
        return
    first = message.reply_to_message.message_id
    deleted = 0
    for message_id in range(first, max(0, first - count), -1):
        try:
            await context.bot.delete_message(update.effective_chat.id, message_id)
            deleted += 1
        except TelegramError:
            continue
    try:
        await message.delete()
    except TelegramError:
        pass
    await log(context, update.effective_chat.id, update.effective_user.id, None, f"purge:{deleted}")


COMMANDS = {
    "start": start, "help": help_command, "setup": setup, "status": status,
    "rules": rules, "setrules": setrules, "warn": warn, "unwarn": unwarn,
    "mute": mute, "unmute": unmute, "ban": ban, "unban": unban, "purge": purge,
}
