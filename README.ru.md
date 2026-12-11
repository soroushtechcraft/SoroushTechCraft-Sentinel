# SoroushTechCraft Sentinel

Sentinel — Python-бот для управления группами Telegram. В нём собраны основные инструменты модерации, работы с правилами группы и базовой защиты от потока сообщений.

[فارسی](README.fa.md) | [English](README.md) | [Русский](README.ru.md)

**[📚 Полная вики на русском](docs/wiki/Home-ru.md)** · [English Wiki](docs/wiki/Home.md) · [Вики فارسی](docs/wiki/Home-fa.md)

## Статус
Текущая версия MVP включает Telegram polling, команды модерации с проверкой прав, SQLite, предупреждения, журнал действий, базовый flood detector, Docker и CI. ИИ, CAPTCHA, панель управления, плагины и расширенная автоматизация пока входят в план и ещё не реализованы в рабочей версии.

## Быстрый запуск
Создайте бота через @BotFather, установите Python 3.11+ и выполните:

```bash
git clone https://github.com/soroushtechcraft/SoroushTechCraft-Sentinel.git
cd SoroushTechCraft-Sentinel
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
```

Укажите `TELEGRAM_BOT_TOKEN` в `.env` и запустите `python -m sentinel`.

Подробности по Windows, Docker, командам, конфигурации и безопасности доступны в [русской вики](docs/wiki/Home-ru.md).

## Команды
`/setup`, `/status`, `/rules`, `/setrules`, `/warn`, `/unwarn`, `/mute`, `/unmute`, `/ban`, `/unban`, `/purge`.

Команды с целью нужно отправлять ответом на сообщение участника. Разрешения Telegram обязательны.

## Разработка
```bash
pip install -e ".[dev]"
ruff check .
pytest
docker compose up --build -d
```

Документация: [архитектура](docs/ARCHITECTURE.md) · [безопасность](docs/SECURITY.md) · [план развития](docs/ROADMAP.md) · [участие](CONTRIBUTING.md)

Лицензия MIT.
