# Locale

The base install includes Babel formatting and timezone data. Install
one or more language extras, or every integration together.

```sh
python -m pip install 'papilio-locale[fa]'
python -m pip install 'papilio-locale[all]'
```

## Formatting numbers and dates

```python
from datetime import UTC, datetime
from decimal import Decimal

from papilio_locale.formatting import Locale

report = Locale("de-DE", timezone="Europe/Berlin")
assert report.currency(Decimal("1234.50"), "EUR") == "1.234,50\xa0€"
assert report.parse_decimal("1.234,50") == Decimal("1234.50")
assert (
    report.datetime(
        datetime(2024, 3, 19, 23, 30, tzinfo=UTC),
        style="yyyy-MM-dd HH:mm",
    )
    == "2024-03-20 00:30"
)
```

Each formatter has an explicit locale and optional display timezone.
The package supplies timezone data for systems without their own.
Use `decimal`, `currency`, `percent`, `unit`, and `list` for values in
reports, or `date`, `datetime`, `time`, and `relative` for temporal values.
`parse_decimal` accepts Unicode decimal digits and returns a finite
`Decimal` using Babel's strict separator rules.
Pass an aware `datetime` for timezone conversion. `time` displays a
wall-clock time. `date` formats a Gregorian Python date.
See [dates and calendars](dates.md) for parsing human input, DST validation,
date ranges, Jalali timestamps, and additional calendars.

Babel's `numbering_system` selects separator and sign symbols. Use the
language tools when the output needs a particular set of digit characters.
`ascii_digits` converts any Unicode decimal digits to ASCII and preserves
other characters, including leading zeroes, punctuation, and half-spaces.

## Language modules

| Import from `papilio_locale` | Extra | Tools |
| --- | --- | --- |
| `fa` | `fa` | Persian letter normalization, number words, and `fa.jalali` |
| `ar` | `ar` | Arabic tashkeel removal, ligature normalization, and hamza normalization |
| `en` | `en` | Noun plurals, ordinals, and number words |
| `ja` | `ja` | Hiragana, Katakana, and full-width or half-width conversion |
| `zh` | `zh` | Simplified, traditional, and regional Chinese conversion |
| `fr`, `de`, `es` | `fr`, `de`, `es` | Number, ordinal, and amount words |
| `pt` | `pt` | Portuguese number, ordinal, and amount words with a `PT` or `BR` region |
| `ru` | `ru` | Russian lemmas and grammatical word forms |
| `tr` | `tr` | Turkish number and ordinal words |
| `hi` | `hi` | Non-negative integer wording in Hindi |

```python
from datetime import date
from decimal import Decimal

from papilio_locale import en, pt, zh
from papilio_locale.fa import jalali
from papilio_locale.text import ascii_digits

assert ascii_digits("۰۰١۲") == "0012"
day = jalali.parse("۱۴۰۳/۰۱/۰۱")
assert day == date(2024, 3, 20)
assert jalali.format(day, digits="en") == "1403/01/01"
assert en.plural("person", count=2) == "people"
assert pt.amount_to_words(Decimal("12.34"), region="BR") == (
    "doze reais e trinta e quatro centavos"
)

converter = zh.Converter("s2twp")
assert converter.convert("软件") == "軟體"
```

Reuse a Chinese `Converter` or a Russian `Analyzer` across calls. They load
their native dictionary at construction. `jalali.parse` raises `ValueError`
for invalid dates and returns a Python `date` for use in models and storage.
In a [Papilio Tabular](https://github.com/amupouya/papilio-tabular) Excel
model, apply the text functions with Pydantic's
`AfterValidator` on text fields and call `jalali.parse` in a field validator
for a Jalali date column.

## Translating messages

```python
from papilio_locale import messages

catalog = messages.load("locales", domain="orders", languages=["fr-CA", "fr", "en"])
label = catalog.pgettext("button", "Open")
item = catalog.ngettext("order", "orders", 2)
```

Load the application's compiled gettext catalogs at startup. The
returned catalog handles contextual messages and language-specific plurals.
Pass `fallback=True` to use source messages when no catalog can be found.
Message loading and unicode digit conversion use the standard library.
