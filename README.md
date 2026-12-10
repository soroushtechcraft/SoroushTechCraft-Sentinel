# SoroushTechCraft Sentinel

Extensible Telegram group management and protection bot built with Python.

[فارسی](README.fa.md) | [English](README.md) | [Русский](README.ru.md)

> Status: MVP foundation. Current scope: Telegram polling, administrator-only moderation commands, SQLite persistence, warning tracking, audit logging, basic flood protection, Docker and CI. AI, dashboard, CAPTCHA, distributed workers and plugin SDK are roadmap items, not implemented yet.

## Quick start
1. Create a bot with @BotFather.
2. Add it to your group and grant only the Telegram permissions required by enabled features.
3. Install Python 3.11+:

~~~bash
git clone https://github.com/soroushtechcraft/SoroushTechCraft-Sentinel.git
cd SoroushTechCraft-Sentinel
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
~~~

Set TELEGRAM_BOT_TOKEN in .env and run: python -m sentinel

Windows PowerShell: use .venv\Scripts\Activate.ps1 and Copy-Item .env.example .env.

## Commands
- /start, /help — help
- /setup, /status — initialize and inspect group settings (admins)
- /warn, /unwarn — reply to a member
- /mute [10m], /unmute — reply to a member
- /ban — reply to a member; /unban USER_ID
- /rules, /setrules TEXT
- /purge [count] — reply to a message; maximum 100 messages

Moderation commands require a replied-to target. Admins, the group owner, the bot itself and the command sender cannot be targeted. Telegram bot permissions still apply.

## Development
~~~bash
pip install -e ".[dev]"
ruff check .
pytest
docker compose up --build -d
~~~

See docs/ARCHITECTURE.md, docs/SECURITY.md and docs/ROADMAP.md.

## Roadmap
- [x] Core bot, SQLite, moderation, audit log and flood guard
- [ ] Welcome messages, link policy, newcomer verification
- [ ] Configurable rules and scheduled announcements
- [ ] Analytics and admin reports
- [ ] Opt-in AI assistance with human review
- [ ] FastAPI dashboard and multi-group control plane
- [ ] Plugin SDK, PostgreSQL and Redis

MIT License.
