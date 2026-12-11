# SoroushTechCraft Sentinel

Sentinel رباتی مبتنی بر Python برای مدیریت گروه‌های تلگرام است. فرمان‌های اصلی مدیریت اعضا، قوانین گروه و کنترل اولیهٔ پیام‌های پرتکرار در یک ابزار جمع شده‌اند.

[فارسی](README.fa.md) | [English](README.md) | [Русский](README.ru.md)

**[📚 ویکی جامع فارسی](docs/wiki/Home-fa.md)** · [English Wiki](docs/wiki/Home.md) · [Русская Wiki](docs/wiki/Home-ru.md)

## وضعیت
نسخه فعلی MVP شامل Telegram polling، فرمان‌های مدیریتی با کنترل دسترسی، SQLite، اخطار، گزارش عملیات، تشخیص اولیه Flood، Docker و CI است. هوش مصنوعی، CAPTCHA، داشبورد، افزونه‌ها و اتوماسیون پیشرفته در نقشه راه هستند و هنوز در نسخه اجرایی پیاده‌سازی نشده‌اند.

## نصب سریع
۱. با @BotFather ربات بسازید و توکن را محرمانه نگه دارید.
۲. Python 3.11+ نصب کنید:

```bash
git clone https://github.com/soroushtechcraft/SoroushTechCraft-Sentinel.git
cd SoroushTechCraft-Sentinel
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
```

در `.env` مقدار `TELEGRAM_BOT_TOKEN` را تنظیم کنید و اجرا کنید: `python -m sentinel`.

راهنمای ویندوز، Docker، فرمان‌ها، تنظیمات و امنیت در [ویکی فارسی](docs/wiki/Home-fa.md) آمده است.

## فرمان‌ها
`/setup`, `/status`, `/rules`, `/setrules`, `/warn`, `/unwarn`, `/mute`, `/unmute`, `/ban`, `/unban`, `/purge`.

فرمان‌های هدف‌دار باید در پاسخ به پیام عضو اجرا شوند. مجوزهای Telegram همچنان اعمال می‌شوند.

## توسعه
```bash
pip install -e ".[dev]"
ruff check .
pytest
docker compose up --build -d
```

مستندات: [معماری](docs/ARCHITECTURE.md) · [امنیت](docs/SECURITY.md) · [نقشه راه](docs/ROADMAP.md) · [مشارکت](CONTRIBUTING.md)

مجوز MIT.
