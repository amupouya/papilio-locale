<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/amupouya/papilio-locale/main/assets/logo-dark.webp">
    <img src="https://raw.githubusercontent.com/amupouya/papilio-locale/main/assets/logo-light.webp" width="540" alt="Papilio Locale">
  </picture>
  <h1>Papilio Locale</h1>
  <p>ابزارهای تایپ‌دار محلی‌سازی، خواندن تاریخ و تقویم برای برنامه‌های ماژولار پایتون</p>
  <p>
    <a href="https://github.com/amupouya/papilio-locale/blob/main/CHANGELOG.md"><img alt="نسخهٔ مخزن 0.1.0" src="https://img.shields.io/badge/version-0.1.0-087D4F"></a>
    <a href="https://pypi.org/project/papilio-locale/"><img alt="نسخهٔ منتشرشده در PyPI" src="https://img.shields.io/pypi/v/papilio-locale?color=087D4F"></a>
    <a href="https://github.com/amupouya/papilio-locale/actions/workflows/ci.yml"><img alt="وضعیت CI روی main" src="https://github.com/amupouya/papilio-locale/actions/workflows/ci.yml/badge.svg?branch=main&amp;event=push"></a>
    <a href="https://t.me/papilio_framework"><img alt="کانال تلگرام Papilio" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-locale/"><img alt="پایتون 3.11–3.14" src="https://img.shields.io/badge/Python-3.11%E2%80%933.14-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/amupouya/papilio-locale/blob/main/LICENSE"><img alt="مجوز MIT" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/amupouya/papilio-locale/blob/main/docs/README.md">مستندات</a> ·
    <a href="https://github.com/amupouya/papilio-locale/releases">انتشارها</a> ·
    <a href="https://github.com/amupouya/papilio-locale/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/amupouya/papilio-locale/blob/main/README.md">English</a>
  </p>
</div>

عدد، ارز و تاریخ را متناسب با زبان خواننده نمایش دهید. تاریخ فارسی و
تقویم‌های دیگر را با انتخاب صریح تقویم بخوانید، بدون اینکه تنظیمات سراسری
زبان فرایند تغییر کند. افزونه‌های زبان و تقویم جداگانه نصب می‌شوند.

برای نمونهٔ فارسی، بسته را با افزونهٔ `fa` نصب کنید.

```sh
python -m pip install 'papilio-locale[fa]'
```

```python
from papilio_locale.fa import jalali

print(jalali.parse("۱۴۰۳/۰۱/۰۱"))
```

خروجی `2024-03-20` است. برای فهرست زبان‌ها و مثال‌های بیشتر،
[راهنمای قالب‌بندی و زبان](https://github.com/amupouya/papilio-locale/blob/main/docs/locale.md) و [راهنمای تاریخ و تقویم](https://github.com/amupouya/papilio-locale/blob/main/docs/dates.md)
را بخوانید.

[مجوز MIT](https://github.com/amupouya/papilio-locale/blob/main/LICENSE)
