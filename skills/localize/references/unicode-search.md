# Unicode, casing and search

The main SKILL.md safety and scope rules take precedence. The target language's special letters,
casing rules and search test words are in the locale pack, section 8; example:
[Turkish](../locales/tr/casing-search.md).

# Target-script characters

Verify UTF-8 support for every letter the target language uses (list them from the locale pack).

Check:

- source files
- database charset
- database collation
- JSON responses
- HTTP headers
- email templates
- push notifications
- fonts

Do not transliterate user-facing text to ASCII unless an external system explicitly cannot handle
Unicode. Example (Turkish): `Şifre -> Sifre` is a defect.

---

# Search behavior and locale-sensitive casing

Some languages case differently from English, so generic case conversion causes display and search
bugs. Example (Turkish): `i -> İ` and `I -> ı`, so `'i'.toUpperCase()` is wrong for Turkish text.

Be careful with:

```text
strtolower
strtoupper
LOWER()
UPPER()
```

For user-facing search, test words from the locale pack that contain the language's special letters,
in both cases.

Do not rewrite search architecture unless there is an actual localization bug. Flag locale casing
problems if discovered.

---

## Normalization, sorting and search regressions
- Detect mojibake (e.g. `Ã`, `Ã©`, `â€™`), U+FFFD, control characters, invisible bidi markers and malformed UTF-8. Some markers are legitimate; inspect context, do not globally strip. Normalize display translations to NFC when compatible; never normalize passwords, IDs, signatures, URLs or arbitrary user content without contract review. Check composed vs decomposed forms (a precomposed letter vs base letter + combining mark).
- Test locale-specific case conversions in the target locale and keep invariant rules for identifiers, HTTP headers, emails/auth keys according to protocol. Do not apply locale casing to machine values. `mb_strtolower` alone is not proof of locale-aware folding. Prefer tested ICU/locale-aware platform APIs, compare actual runtime versions.
- Search/sort cases: upper/lower pairs of every special letter, accented vs unaccented forms; decide explicit accent sensitivity and user-friendly fallback policy. Test autocomplete, pagination, alphabetical headings, filters, unique lookups, full-text and external indexes. Use the target language's collation where required and supported; do not assume MySQL/MariaDB collation names are interchangeable. Verify database version and query plans; assess unique constraints and index rebuild/rollback before proposing schema changes.
- Test fonts in UI/PDF/OS notifications, data import/export, HTTP content type and JSON encoding; UTF-8 preservation end-to-end. Escaped JSON (`é`) can be valid, not a defect by itself.
