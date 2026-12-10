# Architecture

The MVP is a single-process asynchronous Telegram bot using python-telegram-bot and long polling.

- Handlers parse Telegram updates and validate user input.
- Services implement moderation and flood-control policy.
- Storage owns SQLite persistence.
- Configuration validates environment variables at startup.

## Event flow
1. Telegram sends an update.
2. The command handler checks the sender's live administrator status.
3. The handler validates the replied-to target and rejects self, bot and administrator targets.
4. The Telegram Bot API performs the moderation action.
5. Sentinel stores an audit event after success.

## Current limitations
- Flood state is in memory and resets when the process restarts.
- SQLite is suitable for small single-instance deployments, not horizontal scaling.
- Purge can only attempt deletion for message IDs in the requested range.
- Telegram permissions determine whether an action succeeds.
- No AI provider is called and no message text is sent to external services.

## Evolution
Add schema migrations and repository interfaces, configurable link rules, newcomer verification, scheduled jobs, PostgreSQL/Redis, a FastAPI control plane, and a versioned plugin API with explicit capabilities.
