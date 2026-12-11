# Operations handbook

This page covers the first deployment and the commands an administrator is likely to use. Sentinel is still an MVP, so start in a test group before giving it responsibility for a live community.

## First deployment

1. Create a bot with BotFather and keep the token private.
2. Add it to a test group.
3. Grant only the Telegram permissions needed for the moderation actions you plan to test.
4. Copy `.env.example` to `.env` and set `TELEGRAM_BOT_TOKEN`.
5. Install Python 3.11 or newer, then install the project with `pip install -e .`.
6. Start the bot with `python -m sentinel`.
7. As a group administrator, send `/setup`.
8. Test each moderation command with a non-admin test account before using the bot in a real community.

## Commands

| Command | Purpose |
|---|---|
| `/start`, `/help` | Welcome message and help |
| `/setup` | Initialize Sentinel for the current group |
| `/status` | Show the stored group status |
| `/rules` | Display the current group rules |
| `/setrules TEXT` | Replace the group rules |
| `/warn`, `/unwarn` | Add or remove a warning; reply to the member's message |
| `/mute [10m]` | Restrict a member; reply to their message |
| `/unmute` | Restore the member's send permissions; reply to their message |
| `/ban` | Ban a member; reply to their message |
| `/unban USER_ID` | Unban a member by numeric Telegram user ID |
| `/purge [1-100]` | Attempt to delete a range ending at the replied-to message |

For commands that target a member, reply to that member's message. Telegram permissions and API restrictions still apply; a command being accepted by Sentinel does not guarantee that Telegram will carry out every requested action.

## Runtime configuration and data

- `SENTINEL_DB_PATH` selects the SQLite database (default: `data/sentinel.db`).
- `SENTINEL_LOG_LEVEL` controls logging (default: `INFO`).
- `SENTINEL_FLOOD_LIMIT` and `SENTINEL_FLOOD_WINDOW` configure the in-memory flood detector.
- Back up the database while the bot is stopped, or use a SQLite backup method that produces a consistent copy.
- Keep `.env`, the database, and production logs out of source control.

## Known limitations

The flood detector currently keeps its state in process memory, so a restart clears its history. Purge is best-effort: Telegram may refuse to delete old, protected, or otherwise unavailable messages.

The current release does not include a web dashboard, AI moderation, CAPTCHA, a plugin loader, a scheduler, or coordination between multiple workers. These items are planned work, not available features.
