# Architecture and extension points

The application is divided into four responsibilities:

- **Bot/application layer** — Telegram polling, command registration and lifecycle.
- **Handlers** — Telegram update parsing, authorization checks and user feedback.
- **Services** — domain behavior such as flood detection and moderation policy.
- **Storage** — SQLite persistence and audit records.

## Design rules for future modules
1. Keep Telegram-specific objects at the adapter boundary.
2. Put policy in services so it can be tested without Telegram.
3. Use explicit interfaces for storage and external providers.
4. Make background work idempotent and safe to retry.
5. Apply per-group configuration and rate limits.
6. Treat all user content as untrusted input.
7. Default new automation to dry-run or human approval until configured.
8. Keep secrets in environment variables or a dedicated secret manager.

## Planned component boundaries
- Verification service: challenge creation, expiry, attempt limits and membership state.
- AI provider interface: pluggable model adapters, timeouts, redaction, cost limits and human review.
- Plugin host: signed/allowlisted plugins, declared permissions, version constraints and isolated execution.
- Automation engine: typed triggers, validated conditions, bounded actions, audit trail and kill switch.
- Dashboard API: authenticated sessions, CSRF protection, role-based access and per-group authorization.
- Distributed runtime: PostgreSQL migrations, Redis rate limits/queues and worker leases.

These are architectural targets, not claims about existing code.
