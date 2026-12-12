# Arabic (`ar`) locale pack

> **Status:** unreviewed starter — native reviewers wanted.
> Native speakers: please correct anything below in a pull request, especially the noun forms in section 4.
> Everything below is guidance for an agent localizing UI text into this language. Where a rule is a
> style choice rather than a language fact, say so and defer to the project's own glossary or style guide.

Load this file only when the target locale is `ar` (or a regional variant listed below). The core
workflow, contracts and safety rules live in `../SKILL.md` and `../references/`; this pack adds
only what is specific to the language.

## 1. Locale codes and fallback
- `ar` holds the message catalogue, written in Modern Standard Arabic (MSA). Regional tags (`ar-EG`, `ar-SA`,
  `ar-AE`, `ar-MA`, `ar-DZ` …) mostly change **formatting** (digits, calendar, currency), not UI wording.
- Fallback chain: `ar-XX` → `ar` → source language. Add a regional catalogue only when the product asks for
  dialect wording (for example Egyptian or Gulf colloquial marketing copy). Never mix dialect into an MSA catalogue.
- Pass the full regional tag to `Intl` even when messages come from `ar`; the digits differ per region (section 7).

## 2. Register and voice
- **Convention:** formal MSA is the usual default for software UI. If the project already uses a dialect or a
  more casual tone, follow it.
- **Convention:** buttons and menu items commonly use the verbal noun (masdar): `حفظ`, `إلغاء`, `حذف`. It is
  short and has no grammatical gender, unlike the imperative (`احفظ` masc. / `احفظي` fem.). Keep whichever form the
  project already uses, consistently.
- Prefer impersonal or passive phrasing for status and errors; it avoids addressing a gendered "you":
  `تعذّر حفظ الملف.` ("the file could not be saved"), `يُرجى إدخال كلمة المرور.` ("please enter the password").
- No exclamation marks or jokes in errors. Empty states: state the fact, then the action:
  `لا توجد ملفات بعد. يمكنك رفع ملف للبدء.` (unvoweled `يمكنك` fits both genders; the imperative `ارفع` does not).

## 3. Grammar traps in UI strings
**Addressee gender.** Second-person verbs and adjectives mark gender; unvoweled pronoun suffixes (`ك`) usually do not.
```
Bad:  هل أنت متأكد من حذف الحساب؟          (masculine adjective only)
Good: {gender, select, female {هل أنتِ متأكدة من حذف الحساب؟} male {هل أنت متأكد من حذف الحساب؟} other {تأكيد حذف الحساب نهائيًا؟}}
Good: مرحبًا بعودتك                       (no gendered verb or adjective)
```
**Agreement with an interpolated noun.** Adjectives agree with the noun's gender, which the agent cannot know for `{item}`.
```
Bad:  {item} محذوف        (wrong when the value is feminine, e.g. الصورة)
Good: تم حذف {item}        ("deletion of {item} was done": no agreement needed)
```
**Definite article.** `ال` cannot be glued to a placeholder or a Latin brand name.
```
Bad:  افتح ال{appName}
Good: افتح تطبيق {appName}
```
**Word order and concatenation.** Arabic is usually verb-first, and the noun's case changes with its role. Never build
a sentence from fragments (`"تم حذف " + count + " ملفات"`); put the whole sentence in each plural branch (section 4).

## 4. Plurals and selects
CLDR cardinal categories for `ar` (checked with `Intl.PluralRules`): `zero`, `one`, `two`, `few`, `many`, `other`.
Observed: 0 → zero, 1 → one, 2 → two, 3–10 and 103 → few, 11–99 and 111 → many, 100, 101, 102 and 1.5 → other.
Ordinals have only `other`.
```
{count, plural,
  zero  {لا توجد ملفات}
  one   {ملف واحد}
  two   {ملفان}
  few   {# ملفات}
  many  {# ملفًا}
  other {# ملف}
}
```
- Every branch is required; do not copy the `other` text into `two` or `few`.
- The noun form depends on the sentence too: standalone `ملفان` but `تم حذف ملفين`. Translate the full sentence per branch.
- Use `#` (digits) rather than spelled-out numbers; written numbers 3–10 take the opposite gender of the noun.
  `#` is formatted with the message locale, so its digits follow the decision in section 7.
- `select` branches commonly needed: addressee gender (`female` / `male` / `other`) when the product knows it.

## 5. Capitalization and punctuation
- Arabic script has no letter case; `text-transform: uppercase` has no effect on Arabic and should not be relied on.
- Use Arabic punctuation in Arabic text: comma `،` (U+060C), semicolon `؛` (U+061B), question mark `؟` (U+061F).
  The full stop is the ordinary `.`.
- Quotation marks: `«…»` and `"…"` are both in use (**style choice**; follow the project).
- The conjunction `و` attaches to the next word with no space: `Intl.ListFormat('ar')` gives `A وB وC`.
- **Convention:** omit short vowels (tashkeel) except where a word would be ambiguous; keep `ً` in words like `شكرًا`.
- Do not use the Latin comma or question mark inside Arabic sentences.

## 6. Length, layout and script
- **Direction:** set `<html lang="ar" dir="rtl">` (or `dir` on the root of the localized region), not CSS `direction` alone.
- **Logical CSS:** use `margin-inline-start`, `padding-inline-end`, `inset-inline-start`, `text-align: start`,
  `border-start-start-radius`. Replace `left`/`right` in styles that should flip.
- **Mirror:** back/forward arrows, chevrons, breadcrumbs, progress and slider direction, drawers, list indentation.
- **Do not mirror:** logos and brand marks, photos and media, video/audio playback controls, clocks, checkmarks,
  numbers, phone numbers, code, and Latin text.
- **Bidi isolation:** wrap every interpolated value that may be LTR (email, URL, file name, order code, user name,
  phone number) so neutral characters (`+`, `#`, `.`, parentheses) at its edges are not reordered:
```
Bad:  تم إرسال الرمز إلى {email}.
Good: تم إرسال الرمز إلى <bdi>{email}</bdi>.
Plain text (notification, SMS, <title>): "⁨" + email + "⁩"   // FSI … PDI
Phone number: <span dir="ltr">{phone}</span>
```
- **Shaping:** letters join. Never apply `letter-spacing` to Arabic, never wrap single letters in spans
  (typing effects, per-letter animation), never insert tatweel `ـ` (U+0640) by hand.
- **Fonts:** the font stack must include an Arabic-capable face; otherwise glyphs fall back one by one and mix
  styles. Arabic often needs a larger `line-height` than Latin text. Synthetic italic looks wrong; use weight for emphasis.
- **Truncation:** cut by grapheme (`Intl.Segmenter`, `granularity: 'grapheme'`) or with CSS `text-overflow`;
  never `slice()` by code unit, which can split a letter from its vowel marks.
- **Length:** do not assume Arabic is shorter than English. Test the longest strings in narrow layouts.

## 7. Dates, numbers and currency
Real output from Node 26 (ICU 78.3, CLDR 48). Invisible marks are written as `\u` escapes.
```
new Intl.NumberFormat('ar-EG').format(1234567.5)                          "١٬٢٣٤٬٥٦٧٫٥"
new Intl.NumberFormat('ar-SA').format(1234567.5)                          "١٬٢٣٤٬٥٦٧٫٥"
new Intl.NumberFormat('ar').format(1234567.5)                             "1,234,567.5"
new Intl.NumberFormat('ar-AE').format(1234567.5)                          "1,234,567.5"
new Intl.NumberFormat('ar-MA').format(1234567.5)                          "1.234.567,5"
new Intl.NumberFormat('ar-EG', {numberingSystem:'latn'}).format(1234567.5) "1,234,567.5"
new Intl.NumberFormat('ar-EG', {style:'percent'}).format(0.25)            "٢٥٪؜"
new Intl.NumberFormat('ar-EG', {style:'currency', currency:'EGP'}).format(1234.5)  "‏١٬٢٣٤٫٥٠ ج.م.‏"
new Intl.NumberFormat('ar-SA', {style:'currency', currency:'SAR'}).format(1234.5)  "‏١٬٢٣٤٫٥٠ ر.س.‏"
new Intl.NumberFormat('ar-AE', {style:'currency', currency:'AED'}).format(1234.5)  "‏1,234.50 د.إ.‏"
new Intl.DateTimeFormat('ar-EG', {dateStyle:'short'}).format(new Date(2026,11,12))  "١٢‏/١٢‏/٢٠٢٦"
new Intl.DateTimeFormat('ar-EG', {dateStyle:'long'}).format(new Date(2026,11,12))   "١٢ ديسمبر ٢٠٢٦"
new Intl.DateTimeFormat('ar-EG', {timeStyle:'short'}).format(new Date(2026,11,12,14,5)) "٢:٠٥ م"
new Intl.DateTimeFormat('ar-SA-u-ca-islamic-umalqura', {dateStyle:'long'}).format(new Date(2026,11,12)) "٣ رجب ١٤٤٨ هـ"
```
- **Arabic-Indic (`arab`) vs Latin (`latn`) digits is a product decision per region**, not a translation choice.
  On this runtime bare `ar`, `ar-AE`, `ar-MA` and `ar-DZ` defaulted to Latin digits and `ar-EG`, `ar-SA` to Arabic-Indic.
  Defaults differ between runtimes and CLDR versions, so once the product decides, pin it: `numberingSystem: 'arab' | 'latn'`
  or the `-u-nu-` extension.
- Calendar (Gregorian vs Hijri) is also a product decision. `ar-SA` gave Gregorian here; older runtimes may default
  to Hijri. Pin `calendar: 'gregory'` or `'islamic-umalqura'`.
- Keep the U+200F / U+061C / U+00A0 marks that `Intl` returns. Tests must compare against `Intl` output, not hand-typed strings.
- **Never hand-format** dates, digits, percentages or currency in a catalogue string; pass raw values to `Intl` or ICU
  `{amount, number, ::currency/SAR}`, `{d, date, medium}`.
- Numeric inputs must accept both digit sets (`٠–٩` U+0660–0669 and `0–9`; Persian-style `۰–۹` U+06F0–06F9 also occurs).

## 8. Casing, sorting and search
- No case, so case-insensitive search does nothing for Arabic; fold instead (search keys only, never displayed text):
  strip tashkeel and tatweel; treat `أ إ آ` as `ا`; optionally `ى`/`ي` and `ة`/`ه` (**style choice**; confirm with the product).
- `new Intl.Collator('ar', {sensitivity:'base'}).compare('إعدادات', 'اعدادات')` returns `0` on this runtime. Sort with
  `Intl.Collator('ar')`, not by code point.
- Mixed Arabic and Latin lists: the collator orders scripts consistently; do not hand-roll comparison.

## 9. Terminology: common UI terms
| English | Preferred | Avoid | Note |
|---|---|---|---|
| Save | حفظ | احفظ | Masdar is gender-neutral (convention). |
| Cancel | إلغاء | | |
| Delete | حذف | مسح | `مسح` fits "Clear" / "Erase". |
| Settings | الإعدادات | | |
| Sign in / Log in | تسجيل الدخول | | |
| Sign up | إنشاء حساب | التسجيل | `التسجيل` alone is easily confused with signing in. |
| Sign out | تسجيل الخروج | | |
| Dashboard | لوحة التحكم | داشبورد | Avoid transliteration. |
| Search | بحث | | |
| Loading… | جارٍ التحميل… | | `جاري` is also common (style choice). |
| Something went wrong | حدث خطأ ما | | |
| Edit | تعديل | | |
| Upload | رفع | تحميل | `تحميل` is used for both upload and download in different regions. |
| Download | تنزيل | تحميل | Same ambiguity. |
| Share | مشاركة | | |
| Copy / Paste | نسخ / لصق | | |
| Notifications | الإشعارات | | |
| Profile | الملف الشخصي | | |
| Password | كلمة المرور | | |
| Email address | البريد الإلكتروني | إيميل | |
| Retry | إعادة المحاولة | | |
| Next / Back | التالي / رجوع | | |

## 10. English that may stay
- Brand and product names stay in their original script; isolate them with `<bdi>` or FSI/PDI.
- Code, file extensions, keyboard shortcuts, command names and placeholders such as `{count}` stay as they are.
- Acronyms such as API, URL, USB, Wi-Fi are often kept in Latin script; follow the project glossary.
- Must be translated even though developers often skip them: `aria-label`, `alt`, `title` attributes, input
  placeholders, page titles, email subjects, push notifications, validation messages, units (`Intl` unit style).

## 11. Review checklist
- [ ] `dir="rtl"` is set on the localized root; no physical `left`/`right` styles remain where layout should flip.
- [ ] Directional icons are mirrored; logos, media controls, numbers and phone numbers are not.
- [ ] Every interpolated LTR value is isolated (`<bdi>` or U+2068…U+2069).
- [ ] Plural messages have all six branches, each a full sentence.
- [ ] No gendered verb or adjective addresses the user unless a `select` on gender exists.
- [ ] Arabic punctuation `، ؛ ؟` in Arabic sentences; no Latin `, ?`.
- [ ] Digits and calendar are pinned to the product's decision; nothing is hand-formatted.
- [ ] No `letter-spacing`, per-letter spans or code-unit truncation on Arabic text.
- [ ] Terms match the project glossary; no mix of synonyms for the same action.

## 12. Sources
- Unicode CLDR: https://cldr.unicode.org/ (plural rules: https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html)
- W3C Internationalization: https://www.w3.org/International/ — inline bidi markup: https://www.w3.org/International/articles/inline-bidi-markup/
- W3C, Arabic & Persian Layout Requirements (alreq): https://www.w3.org/TR/alreq/
- Unicode Bidirectional Algorithm (UAX #9): https://www.unicode.org/reports/tr9/
- ICU MessageFormat: https://unicode-org.github.io/icu/userguide/format_parse/messages/
- Microsoft localization style guides (Arabic): https://learn.microsoft.com/en-us/globalization/reference/microsoft-style-guides
- Apple Human Interface Guidelines, Right to left: https://developer.apple.com/design/human-interface-guidelines/right-to-left
- Material Design, Bidirectionality: https://m3.material.io/foundations/layout/understanding-layout/bidirectionality-rtl
