# Security checklist

## Before production
- [ ] Use a dedicated bot token and rotate it if exposed.
- [ ] Keep .env, SQLite files, backups and logs out of Git.
- [ ] Grant the minimum Telegram administrator rights.
- [ ] Test in a private group before deployment.
- [ ] Restrict access to the host and database backup.
- [ ] Set log retention and disk monitoring.
- [ ] Review admin membership and remove former administrators.
- [ ] Set conservative flood thresholds and monitor false positives.
- [ ] Provide a human appeal path for moderation decisions.

## AI and plugins (future requirements)
- Never send group messages to an AI provider without explicit configuration, clear disclosure and a privacy review.
- Minimize and redact data; configure retention and provider policies.
- AI must recommend or queue actions by default, not autonomously issue irreversible bans.
- Plugins must declare capabilities; deny network, filesystem and secret access unless explicitly required.
- Do not execute arbitrary uploaded Python code inside the bot process.
- Keep an emergency disable switch for every automated moderation feature.
