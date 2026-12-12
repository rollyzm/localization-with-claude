# Turkish dates, numbers, currency and addresses

Part of the Turkish pack: [tr.md](../tr.md). The general rules (formatter APIs, canonical storage,
parsing policy, timezones, money exactness) are in
[locale-formatting.md](../../references/locale-formatting.md). Outputs below were checked with
Node.js `Intl` (ICU/CLDR) for `tr-TR`; confirm against the project's runtime.

## Date and time

```text
22.09.2026               Intl.DateTimeFormat('tr-TR', {dateStyle: 'short'})
22 Eyl 2026              {dateStyle: 'medium'}
22 Eylül 2026            {dateStyle: 'long'}
22 Eylül 2026 Salı       {dateStyle: 'full'}
14:30                    {timeStyle: 'short'}  (24-hour)
```

Avoid US-style display (`09/22/2026`, `2:30 PM`) unless explicitly needed.

Flutter, locale-aware `intl` (intent):

```dart
DateFormat.yMMMMd('tr_TR')
DateFormat.Hm('tr_TR')
```

Laravel/PHP, Carbon locale when appropriate (prefer per-instance formatting; do not globally mutate
formatting behavior without checking existing app expectations):

```php
Carbon::setLocale('tr');
```

- Timezone: use IANA `Europe/Istanbul` when appropriate, not a fixed UTC+3 assumption for all
  historical dates.
- Calendars and date pickers: the week starts on Monday (CLDR `firstDay: 1` for `tr-TR`).
- Relative time: `Intl.RelativeTimeFormat('tr-TR').format(-2, 'minute')` gives `2 dakika önce`.

## Numbers

```text
1.234        not 1,234
1.234,56     not 1,234.56
%25          Intl.NumberFormat('tr-TR', {style: 'percent'}).format(0.25)
```

Use locale-aware number formatting for display. Do not alter numeric API payloads or stored database
values. `%25` represents 25%; do not silently switch between fraction 0.25 and 25.

Input parsing under a known Turkish input policy: `1.250,50` → canonical 1250.50; `1.000` → 1000.
Never guess ambiguous mixed-locale input.

## Currency (Turkish lira, `TRY`)

```text
₺1.250,00      Intl.NumberFormat('tr-TR', {style: 'currency', currency: 'TRY'})
1.250,00 TL    alternative, depending on existing product style
```

Keep storage numeric. Never store formatted currency strings when existing logic expects decimal
values. The API stays structurally unchanged; only presentation is localized:

```json
{
  "price": 1250.00,
  "currency": "TRY"
}
```

Test zero, negative, refunds, large values, precision, TRY and non-TRY currencies. Never convert
currencies because the locale changed.

## Phone, address, IBAN

- Phone display example: `+90 532 123 45 67`. Validate via the existing phone library/region policy,
  keep canonical E.164 where the contract uses it, accept international numbers when supported. Do
  not infer Turkish nationality or location from locale.
- Address: il/ilçe/mahalle, postal code, country, address lines. Field labels: City → İl,
  District → İlçe, Neighborhood → Mahalle. Do not translate actual user addresses or replace the
  address schema.
- IBAN: display groups and validation (country length/checksum); keep canonical
  representation; never expose full private financial identifiers in reports.

## Units

km, kg, °C and domain precision; do not silently convert physical units. Test CNC measurements and
fish lengths where applicable. Display unit spacing consistently.
