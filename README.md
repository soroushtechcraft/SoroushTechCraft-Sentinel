# SoroushTechCraft Sentinel

Sentinel is a Python bot for managing Telegram groups. It brings common moderation tasks—warnings, mutes, bans, rules, and basic flood control—into one place.

[فارسی](README.fa.md) | [English](README.md) | [Русский](README.ru.md)

**[📚 English Wiki](docs/wiki/Home.md)** · [ویکی فارسی](docs/wiki/Home-fa.md) · [Русская Wiki](docs/wiki/Home-ru.md)

## Status
The current MVP includes Telegram polling, permission-checked moderation commands, SQLite, warnings, audit events, a basic flood detector, Docker and CI. AI, CAPTCHA, dashboard, plugins and advanced automation remain roadmap items and are not implemented in the runnable release yet.

## Quick start
Create a bot with @BotFather, install Python 3.11+, then:

```bash
git clone https://github.com/soroushtechcraft/SoroushTechCraft-Sentinel.git
cd SoroushTechCraft-Sentinel
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
```

Set `TELEGRAM_BOT_TOKEN` in `.env` and run `python -m sentinel`.

See the [English Wiki](docs/wiki/Home.md) for Windows, Docker, commands, configuration, operations and security guidance.

## Commands
`/setup`, `/status`, `/rules`, `/setrules`, `/warn`, `/unwarn`, `/mute`, `/unmute`, `/ban`, `/unban`, `/purge`.

Targeted moderation commands must be sent as replies to the target member's message. Telegram bot permissions still apply.

## Development
```bash
pip install -e ".[dev]"
ruff check .
pytest
docker compose up --build -d
```

Documentation: [Architecture](docs/ARCHITECTURE.md) · [Security](docs/SECURITY.md) · [Roadmap](docs/ROADMAP.md) · [Contributing](CONTRIBUTING.md)

MIT License.
