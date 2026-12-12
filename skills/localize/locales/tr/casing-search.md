# Turkish characters, casing and search

Part of the Turkish pack: [tr.md](../tr.md). General Unicode, normalization and search rules:
[unicode-search.md](../../references/unicode-search.md).

## Turkish characters

Verify UTF-8 support end to end for:

```text
ç Ç ğ Ğ ı İ ö Ö ş Ş ü Ü
```

Check source files, database charset and collation, JSON responses, HTTP headers, email templates,
push notifications and fonts (UI, PDF, OS notifications).

Do not transliterate user-facing text (`Şifre -> Sifre`, `İptal -> Iptal`) unless an external system
explicitly cannot handle Unicode.

ASCII-style Turkish to detect in user-facing text: `Sifre`, `Giris`, `Cikis`, `Iptal`, `Guncelle`
(should be `Şifre`, `Giriş`, `Çıkış`, `İptal`, `Güncelle`). Do not modify identifiers, slugs, code
keys or URLs simply because they omit Turkish characters.

Typical mojibake of Turkish text: `Ä±` (ı), `ÅŸ` (ş), `Ã` sequences. Composed vs decomposed: `ş` vs
`s` + combining cedilla. Escaped JSON `ı` (ı) can be valid, not a defect by itself.

## Casing: dotted and dotless i

Turkish has special casing (checked with `toLocaleUpperCase('tr')` / `toLocaleLowerCase('tr')`):

```text
i -> İ
I -> ı
```

Generic English case conversion (`'i'.toUpperCase()` gives `I`) can cause display and search issues.
Be careful with:

```text
strtolower
strtoupper
LOWER()
UPPER()
```

- `mb_strtolower` alone is not proof of Turkish locale-aware folding. Prefer tested ICU/locale-aware
  platform APIs and compare actual runtime versions.
- Keep invariant casing for identifiers, HTTP headers, emails/auth keys according to protocol. Do
  not apply Turkish casing to machine values.
- CSS `text-transform: uppercase/capitalize` depends on the element's `lang`; check uppercase
  buttons and write the casing into the translation where possible.

## Search and sort

For user-facing search, test words containing:

```text
İstanbul
Isparta
ışık
Şişli
```

Cases: İstanbul/istanbul, Isparta/ısparta, Işık/ışık, Şişli/şişli, Ç/ç, Ö/ö, Ü/ü. Decide accent
sensitivity explicitly (does `sisli` find `Şişli`?) and a user-friendly fallback policy. Test
autocomplete, pagination, alphabetical headings, filters, unique lookups, full-text and external
indexes. Use Turkish collation where required and supported; do not assume MySQL/MariaDB collation
names are interchangeable. Verify database version and query plans; assess unique constraints and
index rebuild/rollback before proposing schema changes.

Do not rewrite search architecture unless there is an actual localization bug. Flag Turkish casing
problems if discovered.

## SMS

Some Turkish letters (e.g. ş, ğ, ı) are not in the GSM-7 basic set; check whether the provider uses
the Turkish national language table (3GPP TS 23.038) or UCS-2 before judging segment counts. Do not blindly strip Turkish diacritics. See
[communications.md](../../references/communications.md).
