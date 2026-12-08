<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/amupouya/papilio-locale/main/assets/logo-dark.webp">
    <img src="https://raw.githubusercontent.com/amupouya/papilio-locale/main/assets/logo-light.webp" width="540" alt="Papilio Locale">
  </picture>
  <h1>Papilio Locale</h1>
  <p>قالب‌بندی تایپ‌دار، ابزارهای زبان، تاریخ و تقویم برای پایتون</p>
  <p><a href="https://github.com/amupouya/papilio-locale/blob/main/docs/README.md">مستندات</a> · <a href="https://github.com/amupouya/papilio-locale/blob/main/CHANGELOG.md">تغییرات</a> · <a href="https://github.com/amupouya/papilio-locale/blob/main/README.md">English</a></p>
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
