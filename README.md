<!-- ALIBODAMA_PROJECT_PREVIEW -->
<div align="center">
  <img src="https://raw.githubusercontent.com/Alibodama/Alibodama/main/assets/projects/vodiwalker-panel.svg" width="100%" alt="vodiwalker panel — ALIBODAMA project preview" />
</div>

# VodiWalker Panel

<div align="center">

**پنل وب مدیریت سرویس، لینک‌ها و اشتراک‌ها**

[🇮🇷 فارسی](README.md)　|　[🇬🇧 English](README.en.md)

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-REST-009688?style=flat-square&logo=fastapi)
![CI](https://github.com/Alibodama/vodiwalker_panel/actions/workflows/ci.yml/badge.svg)

</div>

VodiWalker Panel یک برنامهٔ Python/FastAPI برای مدیریت سرویس، لینک و اشتراک با رابط وب است. برنامه از اجرای مستقیم Uvicorn و Docker پشتیبانی می‌کند.

## امکانات

- پنل وب مبتنی بر FastAPI
- مدیریت لینک‌ها و اشتراک‌ها
- اتصال اختیاری ربات تلگرام
- پشتیبانی از تنظیمات پورت و آدرس عمومی هاست
- ذخیرهٔ داده‌های اجرایی در پوشهٔ دادهٔ قابل تنظیم
- رابط کاربری تحت وب

## پیش‌نیازها

- Python 3.11 یا بالاتر
- pip
- پورت HTTP در دسترس

## نصب و اجرا

```bash
git clone https://github.com/Alibodama/vodiwalker_panel.git
cd vodiwalker_panel
python -m venv .venv
```

فعال‌سازی محیط:

```bash
# Linux / macOS
source .venv/bin/activate

# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

نصب و اجرا:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}
```

در Windows PowerShell اگر متغیر PORT تعریف نشده، می‌توانید از `--port 8000` استفاده کنید.

## اجرای Docker

```bash
docker build -t vodiwalker-panel .
docker run --rm -p 8000:8000 -e PORT=8000 -v vodiwalker-data:/app/data vodiwalker-panel
```

برای اجرای واقعی، مسیر Volume را با `DATA_DIR` یا `RAILWAY_VOLUME_MOUNT_PATH` به فضای ذخیره‌سازی پایدار متصل کنید.

## متغیرهای محیطی

| متغیر | توضیح |
| --- | --- |
| `PORT` | پورت HTTP؛ پیش‌فرض 8000 |
| `DATA_DIR` | مسیر داده‌های اجرایی |
| `RAILWAY_VOLUME_MOUNT_PATH` | مسیر Volume پایدار Railway؛ بر DATA_DIR اولویت دارد |
| `SECRET_KEY` | کلید ثابت و تصادفی برای نشست‌ها/رمزنگاری؛ در محیط هاست تنظیم شود |
| `TELEGRAM_BOT_TOKEN` | توکن ربات، فقط در صورت فعال‌سازی تلگرام |
| `PUBLIC_BASE_URL` | آدرس عمومی سرویس |
| `TCP_PUBLIC_HOST` / `TCP_PUBLIC_PORT` | اطلاعات عمومی اتصال TCP در صورت نیاز |
| `VW_TLS` / `VW_FORCE_PORT` | تنظیم TLS و پورت خروجی کانفیگ |

نمونهٔ متغیرها را فقط با placeholder در تنظیمات هاست وارد کنید. هیچ رمز، توکن یا کلید واقعی را در Git ثبت نکنید.

## ذخیره‌سازی و استقرار

پوشهٔ `data/` برای داده‌های runtime است. در هاست‌هایی که فایل‌سیستم موقت دارند، حتماً Volume پایدار متصل کنید. در صورت پشتیبانی برنامه از ذخیره‌سازی خارجی، قبل از Deploy سازگاری آن را در تنظیمات هاست بررسی کنید.

## بررسی کیفیت کد

```bash
python -m compileall -q .
python -m unittest discover -s tests -v
```

GitHub Actions با هر Push و Pull Request، وابستگی‌ها را نصب می‌کند، کد Python را کامپایل و تست‌های پایه را اجرا می‌کند.

## امنیت

- فایل‌های `data/` و `.env` در Git نادیده گرفته می‌شوند.
- کلیدهای واقعی را فقط در Environment Variables یا Secret Manager هاست قرار دهید.
- برای استقرار عمومی از HTTPS استفاده کنید.
- پیش از انتشار عمومی، رمز مدیر و توکن ربات را به مقادیر یکتا و قوی تغییر دهید.

## پشتیبانی

- [GitHub Issues](https://github.com/Alibodama/vodiwalker_panel/issues)
- [کانال تلگرام](https://t.me/vodiwalkervpn03)

---

<div align="center">
  <a href="https://github.com/Alibodama"><img src="https://img.shields.io/badge/ALIBODAMA-Developer%20Portfolio-15243B?style=for-the-badge&logo=github&logoColor=white" alt="ALIBODAMA Developer Portfolio" /></a>
  <br/><br/>
  <a href="https://github.com/Alibodama">GitHub Profile</a> · <a href="https://www.youtube.com/@alibodama">YouTube</a> · <a href="https://t.me/alibodama">Telegram</a>
  <br/>
  <sub>Part of the ALIBODAMA GitHub workspace. Existing project credits, upstream notices, and license terms remain applicable.</sub>
</div>
