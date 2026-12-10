# Contributing

## Setup
~~~bash
python -m venv .venv
pip install -e ".[dev]"
~~~

## Checks
~~~bash
ruff check .
pytest
~~~

Keep Telegram API calls in handlers or services and persistence in the storage layer. Add tests for normal, edge and failure cases. Never commit tokens, databases, logs or personal information. Document new commands in Persian, English and Russian. Explain security and privacy implications in pull requests.
