# <Language name> (`<code>`) locale pack

> **Status:** <reviewed by N native speakers | unreviewed starter — native reviewers wanted>.
> Everything below is guidance for an agent localizing UI text into this language. Where a rule is a
> style choice rather than a language fact, say so and defer to the project's own glossary or style guide.

Load this file only when the target locale is `<code>` (or a regional variant listed below). The core
workflow, contracts and safety rules live in `../SKILL.md` and `../references/`; this pack adds
only what is specific to the language.

## 1. Locale codes and fallback
Regional variants, which one to default to, and when a variant needs its own catalogue.

## 2. Register and voice
Formal vs informal address, imperative vs infinitive for buttons, how to address the user, tone for
errors and empty states. State the common default for software UI and what to do when the project
already chose differently.

## 3. Grammar traps in UI strings
Gender, case, agreement, articles, word order, suffixes or particles that break when a value is
interpolated (`{name}`, `{count}`, `{date}`). Show a bad and a good message for each.

## 4. Plurals and selects
CLDR plural categories for the language, with an ICU example that covers all of them. Which `select`
branches (gender, case) the language usually needs.

## 5. Capitalization and punctuation
Sentence vs title case for buttons, headings and menu items; quotation marks; spacing before
punctuation; ellipsis; list separators.

## 6. Length, layout and script
Typical expansion versus English, long compounds, line breaking, RTL or vertical text, fonts and
glyph coverage, numerals.

## 7. Dates, numbers and currency
Default formats as produced by `Intl` / CLDR for the main variant (short date, time, decimal and
grouping separators, currency placement). Never hand-format; say which `Intl` options give the
expected output.

## 8. Casing, sorting and search
Locale-sensitive casing, collation and search folding that differ from English.

## 9. Terminology: common UI terms
| English | Preferred | Avoid | Note |
|---|---|---|---|
| Save | | | |
| Cancel | | | |
| Delete | | | |
| Settings | | | |
| Sign in / Log in | | | |
| Sign up | | | |
| Dashboard | | | |
| Search | | | |
| Loading… | | | |
| Something went wrong | | | |

## 10. English that may stay
Brand names, technical terms users expect in English, and terms that must be translated even though
developers often leave them.

## 11. Review checklist
Short, specific checks a reviewer runs on a finished catalogue.

## 12. Sources
Official style guides and standards to verify against (CLDR, platform style guides, national language
authorities). An agent must not present unverified rules as fact.
