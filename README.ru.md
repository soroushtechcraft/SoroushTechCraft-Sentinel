# SoroushTechCraft Sentinel

Расширяемый Python-бот для управления, модерации и защиты групп Telegram.

[فارسی](README.fa.md) | [English](README.md) | [Русский](README.ru.md)

> Статус: основа MVP. Реализованы Telegram polling, команды модерации с проверкой прав, SQLite, предупреждения, журнал действий, базовая защита от flood, Docker, тесты и CI. ИИ, веб-панель, CAPTCHA, распределённые задачи и SDK плагинов пока входят только в план.

## Быстрый запуск
1. Создайте бота через @BotFather.
2. Добавьте его в группу и выдайте только необходимые права.
3. Установите Python 3.11+:

~~~bash
git clone https://github.com/soroushtechcraft/SoroushTechCraft-Sentinel.git
cd SoroushTechCraft-Sentinel
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
~~~

Укажите TELEGRAM_BOT_TOKEN в .env и запустите python -m sentinel.

## Команды
- /start, /help — справка
- /setup, /status — настройка и состояние группы (администратор)
- /warn, /unwarn — ответом на сообщение участника
- /mute [10m], /unmute — ответом на сообщение
- /ban — ответом на сообщение; /unban USER_ID
- /rules, /setrules TEXT
- /purge [count] — ответом на сообщение, максимум 100 сообщений

Команды модерации должны быть ответом на сообщение цели. Нельзя модерировать администраторов, владельца группы, самого бота или отправителя команды.

## Разработка
~~~bash
pip install -e ".[dev]"
ruff check .
pytest
docker compose up --build -d
~~~

## Дорожная карта
- [x] Базовый бот, SQLite, модерация, аудит и flood guard
- [ ] Приветствия, политика ссылок, проверка новичков
- [ ] Настраиваемые правила и отложенные объявления
- [ ] Аналитика и отчёты администраторов
- [ ] Необязательный ИИ с контролем человека
- [ ] FastAPI-панель, SDK плагинов, PostgreSQL и Redis

Лицензия MIT.
