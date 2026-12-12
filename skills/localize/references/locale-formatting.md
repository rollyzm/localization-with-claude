# Locale formatting: dates, numbers, currency, addresses

The main SKILL.md safety and scope rules take precedence. The expected output for the target locale
(date patterns, separators, currency placement, first day of week) is in the locale pack, section 7;
example: [Turkish](../locales/tr/formatting.md).

# Date and time

Use the target locale's date conventions via the platform formatter (`Intl.DateTimeFormat`, ICU,
Flutter `intl`, Carbon/IntlDateFormatter), never hand-built patterns. Use the 12- or 24-hour clock the
locale expects. Avoid source-locale display (e.g. US `09/22/2026`, `2:30 PM`) unless explicitly
needed.

Flutter, locale-aware `intl` (intent):

```dart
DateFormat.yMMMMd(localeName)
DateFormat.Hm(localeName)
```

Laravel/PHP, Carbon locale when appropriate:

```php
Carbon::setLocale($locale);
```

Do not globally mutate formatting behavior without checking existing app expectations; prefer
per-instance formatting.

---

# Numbers

Decimal and grouping separators differ by locale (`1,234.56` vs `1.234,56` vs `1 234,56`). Use
locale-aware number formatting for display.

Do not alter numeric API payloads or stored database values.

---

# Currency

Format money with the locale formatter and the transaction's ISO currency code; symbol position,
spacing and code-vs-symbol follow the locale and the existing product style.

Keep storage numeric. Never store formatted currency strings when existing logic expects decimal
values.

API:

```json
{
  "price": 1250.00,
  "currency": "<ISO 4217 code>"
}
```

should remain structurally unchanged. Only presentation is localized.

---

## Input, parsing and canonical values
- Use locale-aware formatter/parser from the actual platform, not global string replacement. Define allowed separators and grouping, decimal precision, signed values, pasted spaces/NBSP, empty/null, invalid input, overflow and leading zeros. Parse localized user input to a canonical value only under a known input policy for that locale; a string like `1.000` means 1000 in some locales and 1 in others. Never guess ambiguous mixed-locale input. Validate server-side and test round-trip, min/max and invalid formats. IDs/postal codes/phone numbers are strings, not numbers to group. Example (Turkish): [input rules](../locales/tr/formatting.md#numbers).
- Money: preserve ISO code, currency, minor units, rounding/tax and exact decimal/integer minor-unit computation; never convert currencies because locale changed or use binary floating point for financial correctness. Test zero, negative, refunds, large values, precision, the local currency and other currencies. Use locale formatter/design convention consistently. API remains canonical numeric or decimal-string format as specified by contract.
- Percent: formatter output differs by locale (sign position, spacing); a formatted 25% represents 25%, not a silent change between fraction 0.25 and 25. Use formatter semantics. Units km, kg, °C and domain precision; do not silently convert physical units (metric/imperial) because the locale changed. Test domain measurements where applicable. Display unit spacing consistently.
- Dates: locale != timezone. Store/transfer canonical timestamps (usually UTC/ISO 8601, existing contract), convert for display to user's configured zone or product-defined zone; use the IANA zone (e.g. `Europe/Berlin`), not a fixed UTC offset assumption for all historical dates. Preserve date-only values (birthdate, due date) and local scheduled time semantics. Test midnight, UTC day rollover, historic DST, different user zones, 12/24h format, relative time and date picker/calendar first day of week for the locale. Never reinterpret already stored timestamps during translation.
- Phone: display in the national/international format of the existing phone library; validate via existing phone library/region policy, preserve canonical E.164 where contract uses it, accept international numbers when supported. Do not infer nationality/location from locale. Address: local administrative divisions, postal code, country, address lines; do not translate actual user addresses or replace address schema. IBAN display groups and validation (country length/checksum); preserve canonical representation; never expose full private financial identifiers in reports.
- Keep machine-readable CSV/API values locale-neutral where required; human-facing reports may use localized formatting with clear import/export conventions. See surface-audit.md.
