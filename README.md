<div align="center">

# 🎓 University Smart Helpdesk Bot — ربات هوشمند پشتیبانی دانشگاه

**ربات پاسخگو و محاسبه‌گر حقوق برای اعضای هیئت علمی و کارمندان دانشگاه خواجه نصیرالدین طوسی**
*Salary & FAQ assistant for KNTU faculty and staff — built on Bale messenger*

[![Python](https://img.shields.io/badge/python-3.12-blue?logo=python&logoColor=white)](https://www.python.org/)
[![aiogram](https://img.shields.io/badge/aiogram-3.31-2C5BB4?logo=telegram&logoColor=white)](https://docs.aiogram.dev/)
[![Security](https://img.shields.io/badge/security-audit%200--17-success)](security_audit/FINAL_READINESS_REPORT.md)
[![Tests](https://img.shields.io/badge/tests-25%2F25%20passing-brightgreen)](run_tests.py)
[![License](https://img.shields.io/badge/license-MIT-lightgrey)](LICENSE)
[![Status](https://img.shields.io/badge/status-production--ready-success)](security_audit/FINAL_READINESS_REPORT.md)

</div>

---

## 🇮🇷 فارسی

### معرفی
ربات **University Smart Helpdesk** یک دستیار هوشمند پیام‌رسان **بله (Bale)** برای دانشگاه صنعتی خواجه نصیرالدین طوسی است. این ربات حقوق و مزایای **اعضای غیرهیئت علمی (کارمندان)** و **اعضای هیئت علمی** را بر اساس فرمول مصوب محاسبه می‌کند و به سوالات متداول پاسخ می‌دهد.

> ساخته‌شده با [aiogram 3](https://docs.aiogram.dev/) و سازگار با API پیام‌رسان بله (`https://tapi.bale.ai`).

### ✨ امکانات
| امکان | توضیح |
|------|-------|
| 🧮 **محاسبه حقوق کارمندان** | مدرک، مرحله (مقدماتی/مهارتی/رتبه ۱–۳/ممتاز)، پایه و فرمول مصوب |
| 🎓 **محاسبه حقوق هیئت علمی** | جریان محاسبه اختصاصی اعضای هیئت علمی |
| 💬 **سوالات متداول (FAQ)** | پاسخ خودکار به پرسش‌های رایج از بانک داده ساختاریافته |
| 📝 **ثبت سوال** | ارسال پرسش به کارشناس با شماره پیگیری |
| ⌨️ **منوی تعاملی** | کیبورد اینلاین با ناوبری ساده و دکمه بازگشت |
| 🛡️ **زیرساخت امن** | رمزنگاری داده، محدودیت نرخ، مخفی‌سازی PII، پشتیبان‌گیری |

### 🚀 راه‌اندازی سریع
```bash
# 1) کلون
git clone https://github.com/kharazmi-mohammadreza/KNTU-bot.git
cd KNTU-bot

# 2) محیط مجازی
python -m venv .venv
# ویندوز:
.venv\Scripts\activate
# لینوکس/مک:
source .venv/bin/activate

# 3) نصب وابستگی‌ها
pip install -r requirements.txt

# 4) تنظیمات محیطی
cp .env.example .env
# فایل .env را ویرایش کن و BOT_TOKEN را قرار بده

# 5) (اختیاری) بارگذاری FAQ
python seed_faq.py

# 6) اجرا
python -m app.main
# یا در ویندوز:
start_bot.bat
```

### ⚙️ تنظیمات محیطی (`.env`)
```env
BOT_TOKEN=YOUR_BALE_BOT_TOKEN
ADMIN_IDS=                    # شناسه‌های ادمین با کاما جدا شوند (اختیاری)
BOT_API_BASE=https://tapi.bale.ai   # برای بله؛ پیش‌فرض تلگرام است
DB_PATH=data/helpdesk.db
RATE_LIMIT_PER_MINUTE=20
MAX_QUESTION_LENGTH=2000
DATABASE_ENCRYPTION_KEY=      # کلید Fernet برای رمزنگاری دیتابیس
```
> ⚠️ **هرگز فایل `.env` را کامیت نکن.** این فایل در `.gitignore` قرار دارد.

### 🗂 ساختار پروژه
```
KNTU-bot/
├── app/
│   ├── main.py                 # نقطه ورود ربات
│   ├── config.py               # تنظیمات محیطی
│   ├── db/database.py          # لایه دیتابیس SQLite (رمزنگاری Fernet)
│   ├── handlers/               # منو، کارمند، هیئت علمی، FAQ، سوال، ادمین
│   ├── middlewares/            # rate_limit، sqlite_storage
│   ├── services/faq_service.py
│   └── utils/logger.py         # لاگ + PIIRedactionFilter
├── RAG/                        # موتورهای محاسبه + faq_structured.json
├── tests/                      # ۸ فایل تست امنیتی/عملکردی
├── security_audit/             # ۱۳ سند آدیت امنیتی (فاز ۰–۱۷)
├── scripts/backup.py           # پشتیبان‌گیری با پرمیشن ۶۰۰
├── run_tests.py                # اجرای یک‌دستوری همه تست‌ها
├── seed_faq.py · start_bot.bat · requirements.txt · .env.example
```

### 🛡️ امنیت و آدیت (Kharazmi Security Mission)
این پروژه یک مأموریت امنیتی **فازبندی‌شده (Phases 0–17)** را کامل طی کرده است. تمام اسناد و شواهد در پوشه [`security_audit/`](security_audit/) قرار دارد.

- **وضعیت:** ✅ **APPROVED — READY FOR PRODUCTION**
- **تست‌ها:** ۲۵/۲۵ پاس (`python run_tests.py`)
- **Bandit:** ۰ یافته
- **رمزنگاری:** Fernet روی `questions.body` و `feedback.comment` (پیشوند `enc:v1:`)
- **محدودیت‌ها:** OWASP ZAP / Semgrep / pip-audit در محیط لوکال نصب نبودند؛ تست داینامیک محلی جایگزین شد.

| سند | توضیح |
|-----|-------|
| [`MASTER_PLAN.md`](security_audit/MASTER_PLAN.md) | نقشه راه ۱۷ فاز |
| [`FINAL_READINESS_REPORT.md`](security_audit/FINAL_READINESS_REPORT.md) | گزارش آمادگی نهایی |
| [`RISK_REGISTER.md`](security_audit/RISK_REGISTER.md) | ماتریس ریسک |
| [`TEST_REGISTER.md`](security_audit/TEST_REGISTER.md) | ثبت تست‌ها |
| [`CHANGELOG.md`](security_audit/CHANGELOG.md) | تاریخچه تغییرات |
| [`DEPLOYMENT_GUIDE.md`](security_audit/DEPLOYMENT_GUIDE.md) | راهنمای استقرار |
| [`INCIDENT_RUNBOOK.md`](security_audit/INCIDENT_RUNBOOK.md) | رن‌بوک رویداد |
| [`EVIDENCE/`](security_audit/EVIDENCE/) | شواهد ابزارها |

### 🔁 ادامهٔ کار (Checkpoint)
برای ادامهٔ پروژه پس از تغییر مدل یا پایان توکن، فایل [`HANDOFF.md`](HANDOFF.md) را بخوان؛ شامل چک‌پوینت دقیق، نقشه مرحله‌به‌مرحله و اقدامات بعدی (به هر دو زبان) است.

---

## 🇬🇧 English

### Overview
**University Smart Helpdesk** is an intelligent **Bale messenger** bot for Khajeh Nasir Toosi University of Technology (KNTU). It computes salary & benefits for **non-faculty staff** and **faculty members** per the approved formula, and answers common questions.

> Built with [aiogram 3](https://docs.aiogram.dev/), compatible with the Bale API (`https://tapi.bale.ai`).

### ✨ Features
| Feature | Description |
|---------|-------------|
| 🧮 **Staff salary** | Degree, stage (probationary/skilled/rank 1–3/excellent), base & approved formula |
| 🎓 **Faculty salary** | Dedicated calculation flow for faculty members |
| 💬 **FAQ** | Auto-answers common questions from structured data |
| 📝 **Submit question** | Send a question to an expert with a tracking ID |
| ⌨️ **Interactive menu** | Inline keyboard with simple navigation & back button |
| 🛡️ **Secure infrastructure** | DB encryption, rate limiting, PII redaction, backups |

### 🚀 Quick Start
```bash
git clone https://github.com/kharazmi-mohammadreza/KNTU-bot.git
cd KNTU-bot
python -m venv .venv && .venv\Scripts\activate    # Windows
pip install -r requirements.txt
cp .env.example .env                                # set BOT_TOKEN
python seed_faq.py                                  # optional
python -m app.main                                  # or start_bot.bat
```

### ⚙️ Environment (`.env`)
```env
BOT_TOKEN=YOUR_BALE_BOT_TOKEN
ADMIN_IDS=
BOT_API_BASE=https://tapi.bale.ai
DB_PATH=data/helpdesk.db
RATE_LIMIT_PER_MINUTE=20
MAX_QUESTION_LENGTH=2000
DATABASE_ENCRYPTION_KEY=
```
> ⚠️ **Never commit `.env`.** It is listed in `.gitignore`.

### 🛡️ Security Audit (Phases 0–17)
This project completed a phased security mission. All evidence is in [`security_audit/`](security_audit/).
- **Status:** ✅ **APPROVED — READY FOR PRODUCTION**
- **Tests:** 25/25 passing (`python run_tests.py`)
- **Bandit:** 0 findings
- **Encryption:** Fernet on `questions.body` & `feedback.comment` (`enc:v1:` prefix)
- **Local limitations:** OWASP ZAP / Semgrep / pip-audit were not installed; local dynamic tests substituted.

See [`FINAL_READINESS_REPORT.md`](security_audit/FINAL_READINESS_REPORT.md) and [`HANDOFF.md`](HANDOFF.md) for the full state & continuation plan.

---

## 🧮 Formula Summary / خلاصه فرمول
- `رتبه پایه = ضریب حقوقی × (عدد مبنای مرحله + پایه × ۷۵)`
- `فوق‌العاده = رتبه پایه × ضریب فوق‌العاده مرحله`
- `ترمیم حقوق = ضریب آئین‌نامه × ضریب حقوقی`
- `جمع حقوق = رتبه پایه + فوق‌العاده + ترمیم`

## ⚠️ Disclaimer / سلب مسئولیت
اعداد محاسبه‌شده **تخمینی** است و ممکن است با احکام واقعی تفاوت داشته باشد. برای اطلاعات قطعی به امور اداری/مالی دانشگاه مراجعه کنید.
*Calculated figures are estimates and may differ from real payroll. Consult the university's administrative/finance office for definitive values.*

## 📄 License
Distributed under the **MIT** License — see [`LICENSE`](LICENSE).

<div align="center">

**Made with 🛡️ by Kharazmi AI Company — Security-audited · Test-verified · Production-ready**

</div>
