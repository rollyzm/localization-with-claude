# German (`de`) locale pack

> **Status:** unreviewed starter — native reviewers wanted.
> If you are a native speaker, please open a pull request that corrects or confirms the rules below.
> Everything below is guidance for an agent localizing UI text into this language. Where a rule is a
> style choice rather than a language fact, say so and defer to the project's own glossary or style guide.

Load this file only when the target locale is `de` (or a regional variant listed below). The core
workflow, contracts and safety rules live in `../SKILL.md` and `../references/`; this pack adds
only what is specific to the language.

## 1. Locale codes and fallback
- `de` / `de-DE` (Germany) is the usual default; `de-AT` (Austria) and `de-CH` (Switzerland) fall back to it.
- One `de` catalogue normally serves all three. Formatting differences come from `Intl`, not the catalogue.
- Give `de-CH` its own catalogue only if the project wants Swiss spelling: Swiss Standard German does not
  use `ß` and writes `ss` (`Strasse`, `schliessen`). A mechanical `ß` → `ss` pass is usually enough.
- Austrian vocabulary differs in places (CLDR `de-AT` month name `Jänner` for January). Leave it to `Intl`.

## 2. Register and voice
- Choose **Sie** (formal) or **du** (informal) once, from the project glossary or existing strings, and never mix
  them in one product. Business and admin tools often use Sie; many consumer apps use du (convention, not rule).
- Sie and its forms are always capitalized: `Sie`, `Ihr`, `Ihnen`. In UI text `du`/`dein` are normally lowercase.
- Buttons and menu items: the infinitive is the common convention in German software UI.

```text
Bad:  Speichere | Speichern Sie | Löscht
Good: Speichern | Löschen | Erneut versuchen
```

- Errors: neutral and factual, no blame, no exclamation marks. Say what happened and what to do.

```text
Bad:  Sie haben ein falsches Passwort eingegeben!
Good: Das Passwort ist falsch. Bitte versuchen Sie es erneut.     (Sie)
Good: Das Passwort ist falsch. Versuch es bitte noch einmal.     (du)
```

## 3. Grammar traps in UI strings
German nouns have three genders and four cases; articles and adjective endings change with both.
An interpolated noun therefore often breaks the sentence around it.

```text
Bad:  Der {type} wurde gelöscht.        -> "Der Datei wurde gelöscht." (die Datei, das Projekt)
Good: {type} gelöscht.                  or one key per type: "Die Datei wurde gelöscht."
```

```text
Bad:  Neuer {type}                      -> "Neuer Datei"
Good: {type} erstellen  |  separate keys: "Neue Datei", "Neuer Ordner", "Neues Projekt"
```

- Verb position: the finite verb goes to the end of subordinate clauses. Never build a sentence from
  English-ordered fragments (`"Click" + link + "to continue"`); use one message with a tag or placeholder.
- Genitive with names: `{name}s Profil` breaks for names ending in s/x/z (those take only an apostrophe). Prefer
  `Profil von {name}` or a label form `Profil: {name}`.
- Compounds are written together or hyphenated, never with a space. With a placeholder, hyphenate.

```text
Bad:  {product} Einstellungen | E-Mail Adresse
Good: {product}-Einstellungen | Einstellungen für {product} | E-Mail-Adresse
```

## 4. Plurals and selects
CLDR cardinal categories for `de`: **one**, **other** (checked with Node 26.13, ICU 78.3, CLDR 48).
`1` is `one`; `0`, `2`, `1.5` and `1000000` are `other`.

```text
{count, plural,
  =0 {Keine Dateien}
  one {# Datei}
  other {# Dateien}
}
```

- `=0` is an optional exact match, not a CLDR category. Use it when "0 Dateien" reads worse than a sentence.
- Use `select` on the grammatical gender of an interpolated noun only when you cannot restructure:
  `{gender, select, feminine {Die} masculine {Der} neuter {Das} other {Das}} …`. Restructuring is usually better.
- Person references (`{name} hat dich eingeladen`) usually need no gender select.

## 5. Capitalization and punctuation
- All nouns are capitalized (grammar rule). German has no title case: headings, buttons and menu items
  capitalize the first word and nouns only.

```text
Bad:  Neues Projekt Erstellen | Konto Einstellungen
Good: Neues Projekt erstellen | Kontoeinstellungen
```

- Quotation marks: `„…“` (U+201E, U+201C) is the standard German form; `»…«` is also used in print.
  Swiss usage is `«…»`. Follow what the project already uses.
- No space before `: ; ! ?`. Gedankenstrich is an en dash with spaces: `Fertig – alles gespeichert`.
- Ellipsis: use `…` (U+2026). Whether to put a space before it (`Wird geladen …` vs `Wird geladen…`) is a
  style choice; keep the project's existing form.
- Ordinal numbers take a period: `12. Dezember`, `3. Schritt`. Lists use no serial comma: `A, B und C`.
- Abbreviations like `z. B.` take an inner space; in UI text prefer writing them out.

## 6. Length, layout and script
- German text is often noticeably longer than English, and single words can be very long
  (`Benachrichtigungseinstellungen`, `Datenschutzerklärung`). Test the longest strings in narrow buttons, tabs
  and table headers.
- Allow wrapping: set `lang="de"` on the page and use CSS `hyphens: auto`; browsers then hyphenate long
  compounds with a German dictionary.
- A soft hyphen (`&shy;`, U+00AD) inside a compound gives a manual break point
  (`Benachrichtigungs&shy;einstellungen`). Use it only if the project's catalogue allows it, because it is an
  invisible character that can break exact-match tests, search and copy-paste.
- Always write `ä ö ü ß` in UI text. `ae/oe/ue/ss` substitutes are only for identifiers and URLs.
- Fonts must cover `ä ö ü Ä Ö Ü ß` and, if used, capital `ẞ` (U+1E9E).

## 7. Dates, numbers and currency
Never hand-format. Use `Intl.DateTimeFormat`, `Intl.NumberFormat`, `Intl.ListFormat`,
`Intl.RelativeTimeFormat` (or the framework equivalent) with the user's locale. Real output for `de-DE`
(Node 26.13, ICU 78.3, CLDR 48; other versions may differ slightly), date = 12 December 2026, 14:05:

| Call | Output |
|---|---|
| `DateTimeFormat('de-DE',{dateStyle:'short'})` | `12.12.26` (two-digit year) |
| `DateTimeFormat('de-DE',{dateStyle:'medium'})` | `12.12.2026` (prefer when the year matters) |
| `DateTimeFormat('de-DE',{dateStyle:'long'})` | `12. Dezember 2026` |
| `DateTimeFormat('de-DE',{dateStyle:'full'})` | `Samstag, 12. Dezember 2026` |
| `DateTimeFormat('de-DE',{timeStyle:'short'})` | `14:05` (24-hour) |
| `NumberFormat('de-DE').format(1234567.891)` | `1.234.567,891` |
| `NumberFormat('de-DE',{style:'currency',currency:'EUR'}).format(1234.5)` | `1.234,50 €` |
| `NumberFormat('de-DE',{style:'percent'}).format(0.25)` | `25 %` |
| `ListFormat('de-DE').format(['A','B','C'])` | `A, B und C` |
| `RelativeTimeFormat('de-DE',{numeric:'auto'}).format(-1,'day')` | `gestern` |

- Note: the space in `1.234,50 €` and `25 %` is a no-break space (U+00A0), not a normal space.
- `de-AT` gives `€ 1.234,50`; `de-CH` gives `1'234'567.891` and `CHF 1'234.50`. Do not copy `de-DE` patterns.
- Appending `Uhr` after times (`14:05 Uhr`) is a common convention in running text; `Intl` does not add it.

## 8. Casing, sorting and search
- `'straße'.toUpperCase()` returns `STRASSE`; lowercasing gives `strasse`, so case conversion does not
  round-trip. Never uppercase stored text and save it back.
- Capital `ẞ` (U+1E9E) is allowed by the official orthography (since 2017) but `toUpperCase()` never
  produces it. Avoid CSS `text-transform: uppercase` on German text if the project prefers `ẞ`.
- Sorting: `Intl.Collator('de')` sorts umlauts with their base letter (`Apfel, Äpfel, Ofen, Österreich`).
  Phone-book order, where `ä` = `ae`, is `de-u-co-phonebk`. Never sort with `<` on code points.
- Search: `Intl.Collator('de',{sensitivity:'base'})` treats `ä`/`a` and `ß`/`ss` as equal. Users also type
  `ae/oe/ue` for umlauts; matching those too is a common convention.

## 9. Terminology: common UI terms
Follow the project glossary first. These are widely used choices, not mandates.

| English | Preferred | Avoid | Note |
|---|---|---|---|
| Save | Speichern | Sichern | `Sichern` suggests backup |
| Cancel | Abbrechen | Stornieren | `Stornieren` is for orders/bookings |
| Delete | Löschen | | use `Entfernen` for "Remove" (from a list) |
| Settings | Einstellungen | Settings | |
| Sign in / Log in | Anmelden | Einloggen | `Einloggen` is colloquial; some products use it |
| Sign out / Log out | Abmelden | Ausloggen | |
| Sign up | Registrieren | Anmelden | `Anmelden` would collide with Sign in |
| Dashboard | Dashboard / Übersicht | | both common; keep the project's choice |
| Search | Suchen (button) / Suche (field, heading) | | |
| Loading… | Wird geladen… | Laden… | `Laden…` reads as an instruction |
| Something went wrong | Ein Fehler ist aufgetreten | | informal products: `Etwas ist schiefgelaufen` |
| Edit | Bearbeiten | Editieren | |
| Add | Hinzufügen | Addieren | `Addieren` means arithmetic |
| Close | Schließen | | `de-CH`: `Schliessen` |
| Back / Next | Zurück / Weiter | | |
| Upload / Download | Hochladen / Herunterladen | Uploaden | |
| Share | Teilen | | |
| Password | Passwort | | `Kennwort` is also correct; pick one |
| Email address | E-Mail-Adresse | Email, Emailadresse | |
| Account | Konto | | `Account` is also common; pick one |
| Retry | Erneut versuchen | | |
| Required | Erforderlich / Pflichtfeld | | |

## 10. English that may stay
- Brand and product names, code identifiers, file extensions, keyboard key names as printed on keys.
- Established loanwords recorded in German dictionaries: `App`, `Browser`, `Link`, `E-Mail`, `Cookie`,
  `Download` (noun), `Team`, `Feedback`. Write them with German noun capitalization and hyphenation.
- Must be translated even though developers often leave them: button labels (`Save`, `Cancel`, `Submit`),
  `Loading…`, `Settings`, `Sign in`, error messages, empty states, month and day names, `Yes/No`.

## 11. Review checklist
- [ ] One register (Sie or du) throughout; `Sie/Ihr/Ihnen` capitalized.
- [ ] Buttons in infinitive form; no English title case; all nouns capitalized.
- [ ] No article or adjective in front of an interpolated noun unless a gender select covers it.
- [ ] No space-separated compounds (`E-Mail-Adresse`, `{product}-Einstellungen`).
- [ ] `plural` messages have `one` and `other`; placeholders identical to the source.
- [ ] Longest strings tested in narrow layouts; wrapping or hyphenation works.
- [ ] Dates, numbers, currency from `Intl`; no hard-coded `.` or `,` separators.
- [ ] `ä ö ü ß` written out; for `de-CH`, no `ß`.
- [ ] Quotation marks consistent (`„…“` or the project's choice).

## 12. Sources
- Unicode CLDR (plural rules, date/number/currency data): https://cldr.unicode.org/
- Rat für deutsche Rechtschreibung, Amtliches Regelwerk (official orthography, including `ẞ`).
- Duden (spelling, capitalization, compounds, loanwords).
- DIN 5008 (German standard for writing and formatting business text, dates and numbers).
- Microsoft Localization Style Guide for German.
- Apple Human Interface Guidelines and Apple localization documentation.
- Google Material Design and Android localization guidelines.
- An agent must not present unverified rules as fact; when unsure, keep the project's existing choice.
