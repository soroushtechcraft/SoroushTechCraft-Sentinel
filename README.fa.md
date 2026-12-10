# SoroushTechCraft Sentinel

پلتفرم توسعه‌پذیر مدیریت، نظارت و حفاظت گروه‌های تلگرام با Python.

[فارسی](README.fa.md) | [English](README.md) | [Русский](README.ru.md)

> وضعیت: زیرساخت نسخه اولیه (MVP). امکانات پیاده‌سازی‌شده: ربات تلگرام، فرمان‌های مدیریتی با بررسی دسترسی، ذخیره‌سازی SQLite، سیستم اخطار، گزارش اقدامات، مقابله پایه با Flood، Docker، تست و CI. هوش مصنوعی، داشبورد، CAPTCHA، پردازش توزیع‌شده و SDK افزونه‌ها در نقشه راه هستند و هنوز پیاده‌سازی نشده‌اند.

## راه‌اندازی سریع
۱. با @BotFather یک ربات بسازید.
۲. ربات را به گروه اضافه و فقط مجوزهای موردنیاز را به آن بدهید.
۳. Python نسخه 3.11 یا جدیدتر نصب کنید:

~~~bash
git clone https://github.com/soroushtechcraft/SoroushTechCraft-Sentinel.git
cd SoroushTechCraft-Sentinel
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
~~~

در فایل .env مقدار TELEGRAM_BOT_TOKEN را وارد کنید و سپس python -m sentinel را اجرا کنید. در PowerShell از Copy-Item .env.example .env استفاده کنید.

## فرمان‌ها
- /start و /help — راهنما
- /setup و /status — راه‌اندازی و مشاهده وضعیت گروه (مدیر)
- /warn و /unwarn — در پاسخ به پیام عضو
- /mute [10m] و /unmute — در پاسخ به پیام عضو
- /ban — در پاسخ به پیام عضو؛ /unban USER_ID
- /rules و /setrules TEXT
- /purge [count] — پاسخ به پیام؛ حداکثر ۱۰۰ پیام

فرمان‌های مدیریتی باید در پاسخ به پیام عضو هدف اجرا شوند. مدیران، مالک گروه، خود ربات و فرستنده فرمان قابل هدف‌گیری نیستند.

## توسعه
~~~bash
pip install -e ".[dev]"
ruff check .
pytest
docker compose up --build -d
~~~

## نقشه راه
- [x] هسته ربات، SQLite، مدیریت اعضا، گزارش و کنترل Flood
- [ ] پیام خوشامد، سیاست لینک و تأیید اعضای تازه‌وارد
- [ ] قوانین قابل تنظیم و پیام زمان‌بندی‌شده
- [ ] تحلیل و گزارش مدیران
- [ ] هوش مصنوعی اختیاری با نظارت انسانی
- [ ] داشبورد FastAPI، SDK افزونه، PostgreSQL و Redis

مجوز MIT.
