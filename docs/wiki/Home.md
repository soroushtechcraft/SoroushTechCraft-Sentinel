# SoroushTechCraft Sentinel Wiki

[English](Home) · [فارسی](Home-fa) · [Русский](Home-ru)

This wiki explains how to install, configure, operate, and extend Sentinel. It also records which features are already available and which are still planned.

## Documentation
- [Installation, configuration and commands](Operations)
- [Architecture and extension points](Architecture)
- [Security checklist](Security-Checklist)
- [Persian full guide](Guide-fa)
- [Russian full guide](Guide-ru)
- [Project roadmap](../ROADMAP.md)
- [Contributing](../../CONTRIBUTING.md)

## Current release
The MVP includes Telegram polling, administrator-gated moderation commands, SQLite persistence, warning tracking, audit logging, a basic in-memory flood detector, Docker packaging and CI.

## Planned capabilities — not implemented yet
AI-assisted moderation, CAPTCHA/new-member verification, a web dashboard, a permissioned plugin system, advanced automation, PostgreSQL/Redis and distributed workers are future milestones. The wiki describes design goals; it does not mean these features are currently available.

## Important operational notes
- Keep the bot token outside source control.
- Grant only the Telegram permissions required by enabled features.
- Test moderation in a private group before production.
- Flood state is currently in memory and resets on restart.
- Telegram may reject deletion of individual messages; purge is best-effort.

[GitHub repository](https://github.com/soroushtechcraft/SoroushTechCraft-Sentinel) · [Issues](https://github.com/soroushtechcraft/SoroushTechCraft-Sentinel/issues)
