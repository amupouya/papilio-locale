<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/amupouya/papilio-locale/main/assets/logo-dark.webp">
    <img src="https://raw.githubusercontent.com/amupouya/papilio-locale/main/assets/logo-light.webp" width="540" alt="Papilio Locale">
  </picture>
  <h1>Papilio Locale</h1>
  <p>Typed localization, date parsing, and calendar tools for modular Python applications.</p>
  <p>
    <a href="https://github.com/amupouya/papilio-locale/blob/main/CHANGELOG.md"><img alt="Repository version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-087D4F"></a>
    <a href="https://pypi.org/project/papilio-locale/"><img alt="Published version on PyPI" src="https://img.shields.io/pypi/v/papilio-locale?color=087D4F"></a>
    <a href="https://github.com/amupouya/papilio-locale/actions/workflows/ci.yml"><img alt="CI status on main" src="https://github.com/amupouya/papilio-locale/actions/workflows/ci.yml/badge.svg?branch=main&amp;event=push"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-locale/"><img alt="Python 3.11–3.14" src="https://img.shields.io/badge/Python-3.11%E2%80%933.14-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/amupouya/papilio-locale/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/amupouya/papilio-locale/blob/main/docs/README.md">Documentation</a> ·
    <a href="https://github.com/amupouya/papilio-locale/releases">Releases</a> ·
    <a href="https://github.com/amupouya/papilio-locale/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/amupouya/papilio-locale/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Format values for the reader, parse dates in a known language, and convert
between calendars without relying on process-wide locale settings. Use it
in an application, a worker, or a Python script. Language and calendar
backends are independently installable.

## Quickstart

Install Papilio Locale on Python 3.11–3.14.

```sh
python -m pip install papilio-locale
```

Save this as `example.py` and run `python example.py`. It prints `1.234,50 €`.

```python
from decimal import Decimal

from papilio_locale.formatting import Locale

report = Locale("de-DE", timezone="Europe/Berlin")
print(report.currency(Decimal("1234.50"), "EUR"))
```

| Capability | What you can do |
| --- | --- |
| Formatting | Format numbers, currencies, units, lists, relative time, and date ranges. Parse localized decimal input. |
| Languages and translation | Use gettext catalogs and opt-in operations for twelve languages, including Persian normalization and Jalali dates. |
| Dates and timezones | Parse ISO or human dates, validate ambiguous or nonexistent wall times, and add Gregorian months. |
| Calendars | Convert Jalali, Umm al-Qura, Japanese-era, Chinese lunar, and additional civil dates. |

See the [language and formatting guide](https://github.com/amupouya/papilio-locale/blob/main/docs/locale.md), the
[dates and calendars guide](https://github.com/amupouya/papilio-locale/blob/main/docs/dates.md), and the [contributor guide](https://github.com/amupouya/papilio-locale/blob/main/CONTRIBUTING.md).

Powered by [Babel](https://babel.pocoo.org/), Python's gettext and zoneinfo,
and optional native language and calendar libraries.

## License

[MIT](https://github.com/amupouya/papilio-locale/blob/main/LICENSE)
