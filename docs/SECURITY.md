# Security and privacy

- Never commit bot tokens, database files, production logs, or personal data.
- Grant the bot only the Telegram administrator permissions required by enabled features.
- Admin status is checked against Telegram at command time.
- The MVP refuses to moderate administrators and the group owner.
- Warning and audit metadata are stored locally in SQLite.
- Flood state is in memory and resets on restart.
- No AI provider is used in this version.
- Automated moderation can produce false positives; tune limits to group activity.
- Rotate a bot token immediately if it is exposed.
- Report vulnerabilities privately to the maintainer instead of publishing exploit details.
