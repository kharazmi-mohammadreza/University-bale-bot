# 🤖 KNTU-Bot — ربات محاسبه حقوق بازنشستگی دانشگاه خواجه نصیرالدین طوسی

ربات تلگرام/بله (Bale) برای محاسبه حقوق و مزایای **اعضای غیرهیات علمی (کارمندان)** و **اعضای هیات علمی** دانشگاه صنعتی خواجه نصیرالدین طوسی (KNTU)، به همراه پاسخگویی به سوالات متداول.

> ساخته‌شده با [aiogram 3](https://docs.aiogram.dev/) و سازگار با API پیام‌رسان بله (`https://tapi.bale.ai`).

---

## ✨ امکانات

- **محاسبه حقوق کارمندان** — بر اساس مدرک، مرحله (مقدماتی/مهارتی/رتبه ۱-۳/ممتاز)، پایه و فرمول مصوب (ضریب حقوقی، عدد مبنا، فوق‌العاده‌ها، ترمیم).
- **محاسبه حقوق هیات علمی** — جریان محاسبه برای اعضای هیات علمی.
- **سوالات متداول (FAQ)** — پاسخ خودکار به پرسش‌های رایج.
- **منوی تعاملی** — کیبورد اینلاین با ناوبری ساده و دکمه بازگشت به منوی اصلی.
- **زیرساخت آماده** — لاگ‌گیری، تنظیمات مبتنی بر محیط (`.env`)، دیتابیس SQLite.

## 🗂 ساختار پروژه

```
KNTU-bot/
├── app/
│   ├── main.py                 # نقطه ورود ربات
│   ├── config.py               # تنظیمات و متغیرهای محیطی
│   ├── db/
│   │   └── database.py         # لایه دیتابیس (SQLite)
│   ├── handlers/
│   │   ├── main_menu_handler.py
│   │   ├── staff_handler.py
│   │   ├── faculty_handler.py
│   │   ├── faq_handler.py
│   │   ├── question_handler.py
│   │   └── admin_handler.py
│   ├── services/
│   │   └── faq_service.py
│   └── utils/
│       └── logger.py
├── RAG/
│   ├── staff_salary.py         # موتور محاسبه حقوق کارمندان
│   ├── faculty_salary.py       # موتور محاسبه حقوق هیات علمی
│   └── faq_structured.json     # داده‌های سوالات متداول
├── tests/
├── seed_faq.py                 # بارگذاری اولیه FAQ
├── start_bot.bat               # اجرای سریع در ویندوز
├── requirements.txt
├── .env.example
└── .gitignore
```

## 🚀 راه‌اندازی

### پیش‌نیازها
- Python 3.10+ (تست‌شده با 3.12)
- توکن ربات بله (از [BotFather بله](https://ble.ir/BotFather))

### نصب و اجرا

```bash
# 1) کلون مخزن
git clone https://github.com/kharazmi-mohammadreza/KNTU-bot.git
cd KNTU-bot

# 2) ساخت محیط مجازی (پیشنهادی)
python -m venv .venv
# ویندوز:
.venv\Scripts\activate
# لینوکس/مک:
source .venv/bin/activate

# 3) نصب وابستگی‌ها
pip install -r requirements.txt

# 4) تنظیم متغیرهای محیطی
cp .env.example .env
# فایل .env را ویرایش کنید و BOT_TOKEN را قرار دهید

# 5) (اختیاری) بارگذاری FAQ
python seed_faq.py

# 6) اجرا
python -m app.main
# یا در ویندوز:
start_bot.bat
```

### تنظیمات محیطی (`.env`)

نمونه در `.env.example` موجود است. حداقل مقدار مورد نیاز:

```env
BOT_TOKEN=YOUR_BALE_BOT_TOKEN
# سایر تنظیمات اختیاری (ادمین‌ها، مسیر دیتابیس و ...) را در app/config.py ببینید
```

> ⚠️ **هرگز توکن ربات را در مخزن کامیت نکنید.** فایل `.env` در `.gitignore` قرار دارد.

## 🧮 فرمول محاسبه حقوق کارمندان (خلاصه)

- `رتبه پایه = ضریب حقوقی × (عدد مبنای مرحله + پایه × ۷۵)`
- `فوق‌العاده = رتبه پایه × ضریب فوق‌العاده مرحله`
- `ترمیم حقوق = ضریب آئین‌نامه × ضریب حقوقی`
- `جمع حقوق = رتبه پایه + فوق‌العاده + ترمیم`

ضرایب و اعداد مبنا بر اساس جدول مصوب (قابل به‌روزرسانی در `RAG/staff_salary.py`) تنظیم شده‌اند.

## 🛡️ امنیت و آدیت (Kharazmi Security Mission)

پروژه یک مأموریت امنیتی فاز‌بندی‌شده (Phases 0–17) طی کرده است. تمام اسناد
مدیریتی و شواهد در `security_audit/` نگهداری می‌شود:

| فایل | توضیح |
|------|-------|
| `security_audit/MASTER_PLAN.md` | نقشه راه فاز‌ها ۰ تا ۱۷ |
| `security_audit/SECURITY_FINDINGS.md` | لیست یافته‌ها (SEC/OBS) |
| `security_audit/RISK_REGISTER.md` | ماتریس ریسک |
| `security_audit/TEST_REGISTER.md` | ثبت تست‌های اجرایی |
| `security_audit/CHANGELOG.md` | تغییرات امنیتی |
| `security_audit/DEPLOYMENT_GUIDE.md` | راهنمای استقرار |
| `security_audit/SECURITY_HARDENING_CHECKLIST.md` | چک‌لیست سخت‌سازی |
| `security_audit/INCIDENT_RUNBOOK.md` | رن‌بوک رویدادهای امنیتی |
| `security_audit/FINAL_READINESS_REPORT.md` | گزارش آمادگی نهایی |
| `security_audit/EVIDENCE/` | شواهد ابزارها (Bandit، pip-audit، …) |

### وضعیت فعلی (آخرین راستی‌آزمایی)

- **بندیت (Bandit):** ۰ یافته در `app/`، `scripts/`، `run_tests.py`.
- **تست‌ها:** ۲۵/۲۵ پاس (`python run_tests.py`).
- **نسخه‌ها:** همه وابستگی‌ها پین `==` هستند.
- **رمزنگاری دیتابیس:** Fernet field-level روی `questions.body` و `feedback.comment` (نصب `cryptography` لازم است).
- **محدودیت‌های باقی‌مانده:** Semgrep / pip-audit / OWASP ZAP در محیط نصب نیستند (توضیح در `SECURITY_HARDENING_CHECKLIST.md`).

## ⚠️ سلب مسئولیت

اعداد محاسبه‌شده **تخمینی** بوده و ممکن است با احکام واقعی متفاوت باشند. برای اطلاعات قطعی به امور اداری/مالی دانشگاه مراجعه کنید.

## 📄 مجوز

این پروژه تحت مجوز [MIT](LICENSE) منتشر شده است (در صورت افزودن فایل LICENSE).
