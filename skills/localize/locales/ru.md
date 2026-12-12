# Russian (`ru`) locale pack

> **Status:** unreviewed starter — native reviewers wanted.
> Native speakers: please correct anything below in a pull request.
> Everything below is guidance for an agent localizing UI text into this language. Where a rule is a
> style choice rather than a language fact, say so and defer to the project's own glossary or style guide.

Load this file only when the target locale is `ru` (or a regional variant listed below). The core
workflow, contracts and safety rules live in `../SKILL.md` and `../references/`; this pack adds
only what is specific to the language.

## 1. Locale codes and fallback
- One catalogue, `ru`. Regional tags (`ru-RU`, `ru-BY`, `ru-KZ`, …) change formatting such as the default
  currency, not wording. Fallback: `ru-XX` → `ru` → source language.
- Pass the regional tag to `Intl` and the currency code explicitly (section 7).

## 2. Register and voice
- **Convention:** address the user with `вы` (polite/plural). `ты` appears in some consumer and game products;
  follow the project's existing choice and never mix the two.
- **Style choice:** capitalised `Вы` signals personal letters; most UI text uses lowercase `вы`. Follow the project.
- **Convention:** buttons and menu commands use the infinitive: `Сохранить`, `Удалить`, `Отправить`.
  Instructions inside sentences use the polite imperative: `Введите пароль.`
- Errors: impersonal and neutral, no blame, no exclamation marks: `Не удалось сохранить файл.`
- Empty states: fact, then action: `Файлов пока нет. Загрузите первый файл.`

## 3. Grammar traps in UI strings
**Case of interpolated names.** A placeholder cannot decline. Keep it in the nominative.
```
Bad:  Сообщение от {name}                 («от» needs the genitive; the value stays nominative)
Good: Сообщение от пользователя {name}     (the noun takes the case; {name} is in apposition)
Good: Отправитель: {name}
```
**Gender in past tense.** Past-tense verbs and short participles agree with the subject's gender.
```
Bad:  {name} отправил вам файл
Good: {gender, select, female {{name} отправила вам файл} male {{name} отправил вам файл} other {{name} отправил(а) вам файл}}
```
`отправил(а)` as the `other` fallback is a **style choice**; a restructured sentence (`Новый файл от пользователя {name}`) avoids it.

**Agreement with an interpolated noun.** `{item} удалён` is wrong for `папка` (удалена) or `изображение` (удалено).
```
Good: Удалено: {item}
```
**Prepositions.** `в {city}` needs the prepositional case and sometimes `во`; `о`/`об` vary too. Use a label instead.
```
Bad:  Доставка в {city}
Good: Город доставки: {city}
```
**Month names.** Dates use the genitive (`12 декабря`); standalone months are nominative (`декабрь`). Never glue a day
to a month name from a list; `Intl` gives the right form.

## 4. Plurals and selects
CLDR cardinal categories for `ru` (checked with `Intl.PluralRules`): `one`, `few`, `many`, `other`.
Observed: 1, 21 → one; 2, 4, 22 → few; 0, 5, 11, 12, 25, 111 → many; 1.5 → other. Ordinals have only `other`.
```
{count, plural,
  =0    {Файлы не выбраны}
  one   {Выбран # файл}
  few   {Выбрано # файла}
  many  {Выбрано # файлов}
  other {Выбрано # файла}
}
```
- `one` also matches 21, 31, 101 …: always write `#`, never the word `один`.
- `other` covers fractions (`1,5 файла`, genitive singular) and must still be present.
- The verb or participle agrees too, so translate the whole sentence per branch. `Выбраны # файла` is also
  acceptable for `few` (**style choice**).
- `select` branches commonly needed: grammatical gender of the user (`female` / `male` / `other`).

## 5. Capitalization and punctuation
- Sentence case everywhere: buttons, headings, menus, tabs, titles. English Title Case is wrong in Russian:
  `Настройки учётной записи`, not `Настройки Учётной Записи`.
- Month and weekday names are lowercase (`суббота, 12 декабря`).
- Quotation marks: `«ёлочки»` are the standard Russian quotes, `„лапки“` for nested quotes. Some products use
  straight quotes in UI (**style choice**; follow the project).
- No space before `: ; ? !`. Em dash with spaces between clauses (`Файл — 2 МБ`); hyphen only inside words.
- **Convention:** no full stop at the end of buttons, headings, menu items and single-phrase labels; full sentences
  in messages end with a full stop.
- `ё` is optional in standard spelling; writing it consistently (`учётная`, `ещё`) is a **style choice**. Follow the
  project; whichever is chosen, search must treat `е` and `ё` as equal (section 8).
- Ellipsis: one character `…` (`Загрузка…`).

## 6. Length, layout and script
- Russian UI strings are often noticeably longer than English, and words are long (`Конфиденциальность`,
  `Синхронизация`). Allow wrapping in buttons and tabs; test narrow widths.
- With `lang="ru"` set, `hyphens: auto` can hyphenate long words; add `overflow-wrap: anywhere` for URLs and codes.
- Fonts: the web font must include the Cyrillic subset; otherwise Cyrillic falls back to another face mid-word.
  Check subsetted fonts explicitly.
- Abbreviations shorten labels but must be standard (`мин`, `МБ`, `ГБ`, `тыс.`); do not invent new ones.
- Truncate by grapheme (`Intl.Segmenter`) or with CSS `text-overflow`, not with `slice()`.

## 7. Dates, numbers and currency
Real output from Node 26 (ICU 78.3, CLDR 48). ` ` is a no-break space that `Intl` inserts.
```
new Intl.NumberFormat('ru-RU').format(1234567.5)                         "1 234 567,5"
new Intl.NumberFormat('ru-RU').format(1234)                              "1 234"
new Intl.NumberFormat('ru-RU', {style:'percent'}).format(0.25)           "25 %"
new Intl.NumberFormat('ru-RU', {style:'currency', currency:'RUB'}).format(1234.5)  "1 234,50 ₽"
new Intl.NumberFormat('ru-RU', {style:'currency', currency:'USD'}).format(1234.5)  "1 234,50 $"
new Intl.NumberFormat('ru-RU', {notation:'compact'}).format(12345678)    "12\u00A0млн"
new Intl.DateTimeFormat('ru-RU', {dateStyle:'short'}).format(new Date(2026,11,12))   "12.12.2026"
new Intl.DateTimeFormat('ru-RU', {dateStyle:'medium'}).format(new Date(2026,11,12))  "12 дек. 2026 г."
new Intl.DateTimeFormat('ru-RU', {dateStyle:'long'}).format(new Date(2026,11,12))    "12 декабря 2026 г."
new Intl.DateTimeFormat('ru-RU', {dateStyle:'full'}).format(new Date(2026,11,12))    "суббота, 12 декабря 2026 г."
new Intl.DateTimeFormat('ru-RU', {month:'long'}).format(new Date(2026,11,12))        "декабрь"
new Intl.DateTimeFormat('ru-RU', {timeStyle:'short'}).format(new Date(2026,11,12,14,5)) "14:05"
new Intl.ListFormat('ru', {type:'conjunction'}).format(['A','B','C'])                "A, B и C"
new Intl.RelativeTimeFormat('ru').format(-5, 'minute')                              "5 минут назад"
```
- Decimal comma, space grouping, 24-hour time, currency sign after the amount. The group separator character can
  differ between runtimes and CLDR versions; never hard-code it in code or tests, compare with `Intl` output.
- **Never hand-format**: no `amount + " ₽"`, no `"дек."` in catalogues. Use `Intl` or ICU `{d, date, long}`.
- Number parsing must accept a comma as the decimal separator and spaces (including no-break space) in groups.

## 8. Casing, sorting and search
- `toLocaleUpperCase('ru')` / `toLocaleLowerCase('ru')` work as expected (`ёлка` → `ЁЛКА`).
- Sort with `Intl.Collator('ru')`: it places `ё` with `е` (`еж`, `ёж`, `Ель`, `жук`, `яблоко` on this runtime);
  plain code-point sort puts `ё` after `я`.
- Search: fold `ё` → `е` and case. `new Intl.Collator('ru', {sensitivity:'base'}).compare('еж', 'ёж')` is `0`.
- Searching typed in the wrong keyboard layout (Latin letters on a Russian layout) is a product feature, not a translation task.

## 9. Terminology: common UI terms
| English | Preferred | Avoid | Note |
|---|---|---|---|
| Save | Сохранить | Сохранение | Infinitive for commands (convention). |
| Cancel | Отмена | | Dialog button; `Отменить` for cancelling an action or order. |
| Delete | Удалить | Стереть | |
| Settings | Настройки | Опции | |
| Sign in / Log in | Войти | Залогиниться | Slang. |
| Sign up | Зарегистрироваться | | `Регистрация` as a heading. |
| Sign out | Выйти | Разлогиниться | |
| Dashboard | Панель управления | | `Дашборд` exists in some products; follow the glossary. |
| Search | Поиск | | `Найти` as a button. |
| Loading… | Загрузка… | | |
| Something went wrong | Что-то пошло не так | | |
| Edit | Изменить | | `Редактировать` is also common; pick one. |
| Upload | Загрузить | | |
| Download | Скачать | Загрузить | `Загрузить` reads as upload. |
| Share | Поделиться | Расшарить | |
| Copy / Paste | Копировать / Вставить | | |
| Notifications | Уведомления | Нотификации | |
| Profile | Профиль | | |
| Account | Учётная запись | Аккаунт | `Аккаунт` is common in consumer apps (style choice). |
| Password | Пароль | | |
| Email | Электронная почта | Имейл | `Эл. почта` when space is short. |
| Retry | Повторить | | |
| Next / Back | Далее / Назад | | |

## 10. English that may stay
- Brand and product names stay in Latin script unless the brand has an official Russian form.
- Acronyms such as API, URL, USB, Wi-Fi, Bluetooth stay in Latin script.
- `cookie` is usually kept: `файлы cookie`.
- Must be translated: units (`МБ`, `ГБ`, `мин`), `aria-label`, `alt`, input placeholders, page titles, email
  subjects, notifications, validation messages, `OK` (`ОК` in Cyrillic or `Готово`; follow the platform).

## 11. Review checklist
- [ ] One form of address (`вы` or `ты`) throughout; capitalisation of `Вы` matches the project.
- [ ] Buttons and menu items use the infinitive; sentence case everywhere.
- [ ] No placeholder sits where it would need a non-nominative case; no past-tense verb assumes a gender.
- [ ] Plural messages have `one`, `few`, `many`, `other`, each a full sentence with `#`.
- [ ] Quotes and dashes follow the project's choice consistently; `ё` policy is consistent.
- [ ] No hand-formatted numbers, dates, currency or percentages.
- [ ] Long words fit or wrap in buttons, tabs and table headers at narrow widths.
- [ ] Terms match the project glossary; one translation per English term.

## 12. Sources
- Unicode CLDR: https://cldr.unicode.org/ (plural rules: https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html)
- W3C Internationalization: https://www.w3.org/International/
- CSS Text Module Level 3 (hyphenation, line breaking): https://www.w3.org/TR/css-text-3/
- ICU MessageFormat: https://unicode-org.github.io/icu/userguide/format_parse/messages/
- Microsoft localization style guides (Russian): https://learn.microsoft.com/en-us/globalization/reference/microsoft-style-guides
- Android localization guide: https://developer.android.com/guide/topics/resources/localization
- Gramota.ru, Russian language reference portal — name only.
- Rules of Russian spelling and punctuation (1956 rules and their current reference editions) — name only.
