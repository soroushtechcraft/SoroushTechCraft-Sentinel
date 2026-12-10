# Operations handbook

## First deployment
1. Create a Telegram bot with BotFather and keep its token private.
2. Add the bot to a test group.
3. Promote it only with permissions needed for the features you enable (delete messages, restrict members, ban members).
4. Copy .env.example to .env and set TELEGRAM_BOT_TOKEN.
5. Install with Python 3.11+ and run `pip install -e .`, then `python -m sentinel`.
6. Run `/setup` as a group administrator.
7. Test moderation with a non-admin test account before inviting a real community.

## Commands
| Command | Purpose |
|---|---|
| /start, /help | Welcome and help |
| /setup | Initialize this group |
| /status | Show stored group status |
| /rules | Display group rules |
| /setrules TEXT | Replace group rules |
| /warn, /unwarn | Add/remove one warning; reply to target |
| /mute [10m] | Restrict target; reply to target |
| /unmute | Restore send permissions; reply to target |
| /ban | Ban target; reply to target |
| /unban USER_ID | Unban by numeric Telegram user ID |
| /purge [1-100] | Attempt to delete a range ending at replied message |

Commands that moderate a member require a reply to that member's message. Telegram API permissions and Telegram's own restrictions still apply.

## Runtime and data
- SQLite database path: SENTINEL_DB_PATH (default data/sentinel.db).
- Log level: SENTINEL_LOG_LEVEL (default INFO).
- Flood limit/window: SENTINEL_FLOOD_LIMIT and SENTINEL_FLOOD_WINDOW.
- Back up the database while the bot is stopped or use a consistent SQLite backup method.
- Never commit .env or the database to source control.

## Limitations
Flood detection currently lives in process memory and resets after restart. Purge is best-effort: Telegram may reject old, protected, or otherwise undeletable messages. The current release has no web dashboard, AI, CAPTCHA, plugin loader, scheduler, or multi-worker coordination.
