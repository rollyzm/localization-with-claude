# Turkish (`tr`) locale pack

> **Status:** reviewed in production use on a real Next.js app. Corrections from native reviewers are
> welcome.
> Everything below is guidance for an agent localizing UI text into this language. Where a rule is a
> style choice rather than a language fact, it says so; the project's own glossary or style guide wins.

Load this file only when the target locale is `tr` (or `tr-TR` / `tr_TR`). The core workflow,
contracts and safety rules live in `../SKILL.md` and `../references/`; this pack adds only what is
specific to Turkish.

## Files in this pack
| File | Contents |
|---|---|
| [tr/language-quality.md](tr/language-quality.md) | Turkish language standard, preferred UI wording, tone, formal vs modern suffixes, native checks, legal (KVKK), screen-reader and TTS pronunciation |
| [tr/defects.md](tr/defects.md) | Turkish examples for the 13 categories in [defect-taxonomy.md](../references/defect-taxonomy.md) |
| [tr/examples.md](tr/examples.md) | Before/after QA examples, regression rule, Turkish resource-file examples per stack (ARB, Laravel, DB, API, email/push, runtime leaks) |
| [tr/formatting.md](tr/formatting.md) | Dates, times, numbers, percent, TRY, phone, address, units |
| [tr/casing-search.md](tr/casing-search.md) | Turkish characters, I/İ/ı/i casing, mojibake, search and sort tests, SMS encoding |
| [tr/terminology.md](tr/terminology.md) | Common UX terms, translation memory example, domain glossaries |

## 1. Locale codes and fallback
- Default to `tr`. Use `tr-TR` / `tr_TR` (or Flutter `Locale('tr', 'TR')`) only when the stack or
  the existing architecture needs country-specific behavior. Do not invent regional variants.
- Accept `tr`, `tr-TR` and framework-specific `tr_TR` in locale resolution; one catalogue serves all.
- Typical fallback is the source locale (often `en`); keep the project's existing policy and record
  fallback hits during QA ([runtime-leaks.md](../references/runtime-leaks.md)).

## 2. Register and voice
- Common default for software UI (style choice): polite second-person plural (`siz`) with modern
  imperative forms: `girin`, `seçin`, `dokunun`, `kaydedin`. Avoid the extra-formal `-iniz` forms
  (`giriniz`, `seçiniz`, `tıklayınız`) except in legal, governmental or intentionally formal products.
- Buttons are short imperatives or nouns: `Kaydet`, `Sil`, `Giriş Yap`, `Devam Et`. Keep label nouns
  and action verbs distinct (`Ödeme` vs `Öde`).
- Tone: clear, concise, professional, friendly without being informal. Errors are short and
  actionable: `Bir sorun oluştu.`, `Sonuç bulunamadı.`
- If the project already uses `sen` (informal) or `-iniz` forms consistently, keep its choice and fix
  only mixed usage.
- Details: [tr/language-quality.md](tr/language-quality.md).

## 3. Grammar traps in UI strings
- **Suffixes on interpolated values.** Case and possessive suffixes follow vowel harmony and the
  value's last sound, so they cannot be fixed in a template.
  Bad: `{name}'ın profili`. Good: `{name} profili`, `{name} için`.
  Watch `'ın 'in 'un 'ün 'a 'e 'da 'de` next to `{…}`, `:name`, `%s`.
- **Singular noun after a number.** Bad: `5 mesajlar`. Good: `5 mesaj`.
- **No grammatical gender**, but avoid honorific assumptions: `Sayın {name}` only when the product
  already uses it.
- **No sentence assembly from fragments**; word order is verb-final, so English fragment order breaks.
  Translate complete messages.
- **Literal calques.** Bad: `Başarılı bir şekilde güncellendi.` Good: `Başarıyla güncellendi.`
- Examples: [tr/defects.md](tr/defects.md) §5, §12.

## 4. Plurals and selects
- CLDR cardinal categories for `tr`: `one`, `other` (verified with `Intl.PluralRules('tr-TR')`).
  Ordinal: `other` only. Because the noun stays singular after a number, both branches usually read
  the same; an `=0` branch is a product choice.

```text
{count, plural, =0 {Mesaj yok} one {# mesaj} other {# mesaj}}
```

- `select` on gender is rarely needed for grammar. Keep any existing selector values that carry app
  state.

## 5. Capitalization and punctuation
- Sentences, descriptions and dialogs: sentence case
  (`Hesap ayarlarını güncellemek için buraya dokunun.`), not English Title Case.
- Short buttons, tabs and titles: title case such as `Şifreyi Değiştir`, `Giriş Yap` is common;
  follow the product's design convention consistently (style choice).
- Uppercasing must be Turkish-aware (`i` → `İ`); check uppercase buttons
  ([tr/casing-search.md](tr/casing-search.md)).
- Apostrophe separates suffixes from proper nouns and placeholders (`İstanbul'da`); prefer sentence
  structures that avoid a suffix on a placeholder (§3).
- Ellipsis: one consistent form, e.g. `Yükleniyor...`; not `Yükleniyor..`, `Yükleniyor …`,
  `Yükleniyor....` unless the design system specifies otherwise. No space before punctuation, no
  repeated exclamation marks.
- Percent sign precedes the number: `%25`. List: `a, b ve c` (`Intl.ListFormat('tr-TR')`).
- Quotation-mark style is not covered by this pack yet; follow the project style guide.

## 6. Length, layout and script
- Latin script, left-to-right, Western digits. Turkish-specific letters: `ç ğ ı İ ö ş ü` and
  capitals. Fonts (including subsetted web fonts and PDF fonts) must contain all of them; `ğ`, `ş`,
  `İ`, `ı` are the usual gaps.
- Turkish is agglutinative: one word can carry several suffixes, so labels grow. No measured
  expansion ratio is given here; test at the smallest supported width, larger text size and
  landscape. Shorten buttons naturally (`Değişiklikleri Kaydet` → `Kaydet`), never legal or
  explanatory text.

## 7. Dates, numbers and currency
Never hand-format. Outputs from `Intl` for `tr-TR`:

| Value | Output | Options |
|---|---|---|
| Short date | `22.09.2026` | `{dateStyle: 'short'}` |
| Long date | `22 Eylül 2026` | `{dateStyle: 'long'}` |
| Full date | `22 Eylül 2026 Salı` | `{dateStyle: 'full'}` |
| Time | `14:30` (24-hour) | `{timeStyle: 'short'}` |
| Number | `1.234,56` | default |
| Currency | `₺1.250,00` (or product style `1.250,00 TL`) | `{style: 'currency', currency: 'TRY'}` |
| Percent | `%25` | `{style: 'percent'}` |

Week starts Monday. Timezone `Europe/Istanbul` where appropriate. Details, parsing, phone and
address: [tr/formatting.md](tr/formatting.md).

## 8. Casing, sorting and search
- Dotted and dotless i: `i` ↔ `İ`, `ı` ↔ `I`. Default (non-Turkish) casing maps `i` → `I`, which is
  wrong for Turkish display and breaks case-insensitive search.
- Test search and sort with `İstanbul`, `Isparta`, `ışık`, `Şişli`. Decide accent sensitivity
  explicitly. Never apply Turkish casing to identifiers, headers or auth keys.
- Details: [tr/casing-search.md](tr/casing-search.md).

## 9. Terminology: common UI terms
| English | Preferred | Avoid | Note |
|---|---|---|---|
| Save | Kaydet | Kayıt Et | Compact button form; `Değişiklikleri Kaydet` only where space allows |
| Cancel | İptal | Iptal | Dotted capital İ |
| Delete | Sil | | `Kaldır` = Remove; keep the two distinct and consistent |
| Settings | Ayarlar | | |
| Sign in / Log in | Giriş Yap | İçeri İmzala | `Giriş` as a noun label |
| Sign up | Kayıt Ol | mixing `Kaydol` / `Kayıt` | Pick one form per product |
| Dashboard | Panel | Gösterge Paneli | |
| Search | Ara | | |
| Loading… | Yükleniyor... | Yükleniyor.. / Yükleniyor.... | One ellipsis style |
| Something went wrong | Bir sorun oluştu. | Bir şeyler yanlış gitti. | Literal calque |

More: [tr/terminology.md](tr/terminology.md), [tr/language-quality.md](tr/language-quality.md).

## 10. English that may stay
- Brand, company, API, package, framework and third-party service names (Google, Apple, Firebase,
  Stripe, PayPal, OAuth).
- Shared words users read as Turkish or technical: Video, Online, PDF, SMS, API, `token` in technical
  context, OEE.
- Branded product features may stay (e.g. `Boost` in a dating app) when the product decides so.
- Must be translated even though developers often leave them: Dashboard, Checkout, Settings, status
  and role values, empty states, placeholder examples, library default labels.
- Mark every intentional exception with a reason.

## 11. Review checklist
- [ ] Turkish characters present; no ASCII-style `Sifre`, `Giris`, `Iptal` in user-facing text.
- [ ] No `-iniz` forms unless the product is intentionally formal; one register throughout.
- [ ] No suffix attached to a placeholder (`{name}'ın`); singular noun after counts.
- [ ] No literal calques (`başarılı bir şekilde`, `Bir şeyler yanlış gitti`).
- [ ] Sentence case for sentences; consistent button casing; Turkish-aware uppercase.
- [ ] One term per concept (e.g. Abonelik vs Üyelik vs Paket) across the catalogue.
- [ ] Dates `22.09.2026`, 24-hour time, `1.234,56`, TRY formatting via `Intl`, week starts Monday.
- [ ] Search/sort tested with `İstanbul`, `Isparta`, `ışık`, `Şişli`.
- [ ] Fonts render `ğ ş İ ı` in UI, PDF and notifications.
- [ ] Auth errors do not reveal whether an account exists.
- [ ] Ellipsis and punctuation consistent (`Yükleniyor...`).
- [ ] Privacy/consent text flagged for legal review (KVKK); no compliance claims.
- [ ] Turkish pronunciation checked for screen readers and TTS where the product speaks.

## 12. Sources
- Turkish Language Association (TDK), spelling and usage: https://tdk.gov.tr/
- Unicode CLDR locale data (plural rules, date/number patterns): https://cldr.unicode.org/
- Unicode special casing (Turkish i): https://www.unicode.org/Public/UCD/latest/ucd/SpecialCasing.txt
- `Intl` outputs above were checked with Node.js (ICU) for `tr-TR`; runtimes with older ICU data can
  differ. Verify on the project's runtime.
