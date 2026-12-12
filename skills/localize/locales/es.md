# Spanish (`es`) locale pack

> **Status:** unreviewed starter — native reviewers wanted.
> If you are a native speaker, please open a pull request that corrects or confirms the rules below.
> Everything below is guidance for an agent localizing UI text into this language. Where a rule is a
> style choice rather than a language fact, say so and defer to the project's own glossary or style guide.

Load this file only when the target locale is `es` (or a regional variant listed below). The core
workflow, contracts and safety rules live in `../SKILL.md` and `../references/`; this pack adds
only what is specific to the language.

## 1. Locale codes and fallback
- `es-ES` (Spain) and `es-419` (Latin America and the Caribbean) are the two common catalogue targets.
  Country codes (`es-MX`, `es-AR`, `es-CO`, `es-US`, …) usually fall back to `es-419`.
- Check what the project's plain `es` file contains before adding to it; it may be either variant.
- Vocabulary differs (`ordenador`/`computadora`, `móvil`/`celular`, `vosotros`/`ustedes`). If one catalogue
  must serve everyone, use neutral wording and avoid regionalisms; that is a common convention.
- Argentina and Uruguay use *voseo* (`vos tenés`). Most products still use neutral `tú` forms for `es-419`;
  add an `es-AR` catalogue only if the project asks for it.

## 2. Register and voice
- **tú** is common in consumer software in both regions; **usted** is common in banking, government and
  some business tools. Take the choice from the glossary or existing strings and never mix
  (`tu`/`tienes` vs `su`/`tiene`). Plural "you" is `vosotros` in Spain and `ustedes` in Latin America.
- Buttons and menu items: the infinitive is the common convention (`Guardar`, `Cancelar`, `Volver a intentarlo`).
- Instructions use the chosen register: `Introduce tu correo` (tú, Spain), `Ingresa tu correo` (tú, many
  Latin American products), `Ingrese su correo` (usted). The verb choice is regional; follow the glossary.
- Errors: neutral, no blame, say what to do next.

```text
Bad:  ¡Has introducido una contraseña incorrecta!
Good: La contraseña no es correcta. Inténtalo de nuevo.
```

## 3. Grammar traps in UI strings
Nouns are masculine or feminine; articles, adjectives and participles agree with them.

```text
Bad:  {type} eliminado.          -> "Carpeta eliminado." (la carpeta)
Good: one key per type ("Archivo eliminado.", "Carpeta eliminada.") or a gender select (section 4)
```

- Contractions `de + el = del`, `a + el = al` cannot be built around a placeholder.

```text
Bad:  Ir a el {section}  |  Configuración de el {item}
Good: Ir a: {section}    |  Configuración: {item}
```

- `y` becomes `e` before an /i/ sound (`Francia e Italia`) and `o` becomes `u` before an /o/ sound
  (`siete u ocho`). `{a} y {b}` cannot know this; use `Intl.ListFormat('es')`, which applies the rule.
- Possessive with names: `Perfil de {name}` is safe. Never use an English-style `{name}'s`.
- Do not build sentences from fragments: adjective and word order differ from English.
- Inclusive language is a project choice. Options: generic masculine (the RAE position), doublets
  (`usuarios y usuarias`), or neutral rewording (`Te damos la bienvenida` instead of `Bienvenido/a`,
  `las personas usuarias`). The RAE does not accept `@`, `x` or `-e` endings, and they hurt screen readers.
  If the glossary says nothing, neutral rewording is the low-risk default; never invent symbols.

## 4. Plurals and selects
CLDR cardinal categories for `es`: **one**, **many**, **other** (checked with Node 26.13, ICU 78.3, CLDR 48).
- `one`: exactly `1`. Zero is plural in Spanish (`0 archivos`), and `1.5` is `other`.
- `many`: exact multiples of a million such as `1000000` and compact millions (`1 M` with `notation:'compact'`); `1000001` is `other`.
  The category exists for the `de` that follows `millón` (`1 millón de archivos`).
- `other`: everything else.

```text
{count, plural,
  =0 {No hay archivos}
  one {# archivo}
  many {# de archivos}
  other {# archivos}
}
```

- `=0` is optional. The `many` wording is a starting point for a reviewer to confirm. Older runtimes
  report only `one`/`other`; `many` is then unused.
- Gender select with a neutral `other`:
  `{gender, select, female {Bienvenida} male {Bienvenido} other {Te damos la bienvenida}}`.

## 5. Capitalization and punctuation
- Questions and exclamations need an opening mark: `¿…?` and `¡…!`. This is required, not stylistic.
  The opening mark goes where the question starts, which may be mid-sentence.

```text
Bad:  Quieres eliminar este archivo?
Good: ¿Quieres eliminar este archivo?
Good: Si no recuerdas la contraseña, ¿quieres restablecerla?
```

- Sentence case everywhere; Spanish has no title case. Months and weekdays are lowercase (`sábado, 12 de diciembre`).
- Keep accents on capitals (`ÉXITO`, `Configuración`); the RAE requires it.
- No space before `: ; ! ?`. Ellipsis `…` (U+2026). Ordinals: `1.º`, `1.ª`.
- Quotation marks: the RAE recommends `« »` first, then `“ ”`, then `‘ ’`. Many software products use
  `“ ”`; follow the project.
- Lists: no comma before `y`: `A, B y C`.

## 6. Length, layout and script
- Spanish text is often noticeably longer than English; test the longest strings in buttons, tabs and tables.
- Characters to cover: `á é í ó ú ü ñ ¿ ¡` and capitals `Á É Í Ó Ú Ü Ñ`.
- Keep `¿`/`¡` on the same line as the following word; do not let a layout split them.
- Never replace `ñ` with `n` in UI text (`año` and `ano` are different words).

## 7. Dates, numbers and currency
Never hand-format. Use `Intl.DateTimeFormat`, `Intl.NumberFormat`, `Intl.ListFormat`,
`Intl.RelativeTimeFormat` (or the framework equivalent). Real output for `es-ES` (Node 26.13, ICU 78.3,
CLDR 48; other versions may differ), date = 12 December 2026, 14:05:

| Call | Output |
|---|---|
| `DateTimeFormat('es-ES',{dateStyle:'short'})` | `12/12/26` |
| `DateTimeFormat('es-ES',{dateStyle:'medium'})` | `12 dic 2026` |
| `DateTimeFormat('es-ES',{dateStyle:'long'})` | `12 de diciembre de 2026` |
| `DateTimeFormat('es-ES',{dateStyle:'full'})` | `sábado, 12 de diciembre de 2026` |
| `DateTimeFormat('es-ES',{timeStyle:'short'})` | `14:05` |
| `NumberFormat('es-ES').format(1234567.891)` | `1.234.567,891` |
| `NumberFormat('es-ES').format(1234.5)` | `1234,5` (no grouping for four digits) |
| `NumberFormat('es-ES',{style:'currency',currency:'EUR'}).format(1234.5)` | `1234,50 €` |
| `NumberFormat('es-ES',{style:'percent'}).format(0.25)` | `25 %` |
| `ListFormat('es-ES').format(['A','B','C'])` | `A, B y C` |
| `RelativeTimeFormat('es-ES',{numeric:'auto'}).format(-1,'day')` | `ayer` |

- Note: the space before `€` and `%` is a no-break space (U+00A0).
- The missing separator in `1234,5` is CLDR data for `es-ES` (grouping starts at five digits), not a bug.
- Latin America is not one format: `es-MX` and `es-419` give `1,234,567.891` and `2:05 p.m.`;
  `es-AR` gives `1.234.567,891` and `$ 1.234,50`. Always pass the user's actual locale.

## 8. Casing, sorting and search
- Upper/lowercase needs no special mapping; `toUpperCase()` keeps accents (`acción` → `ACCIÓN`).
- `ñ` is a separate letter sorted after `n`: `Intl.Collator('es')` gives `nube, ñu, oso`. `ch` and `ll`
  are no longer separate letters for sorting. Never sort with `<` on code points.
- Search: `Intl.Collator('es',{sensitivity:'base'})` treats `á`/`a` as equal but **not** `ñ`/`n`.
  Users often type without accents; whether `n` should also match `ñ` is a product decision.

## 9. Terminology: common UI terms
Follow the project glossary first. These are widely used choices, not mandates. "ES" = Spain, "LatAm" = es-419.

| English | Preferred | Avoid | Note |
|---|---|---|---|
| Save | Guardar | Salvar | |
| Cancel | Cancelar | | |
| Delete | Eliminar | | `Borrar` is also common |
| Settings | Configuración | Settings | `Ajustes` also used on some platforms |
| Sign in / Log in | Iniciar sesión | Loguearse, Logearse | |
| Sign out / Log out | Cerrar sesión | Desloguearse | |
| Sign up | Registrarse / Crear cuenta | | |
| Dashboard | Panel | Dashboard | `Panel de control` also common |
| Search | Buscar | | noun: `Búsqueda` |
| Loading… | Cargando… | | |
| Something went wrong | Se produjo un error | | informal products: `Algo salió mal` |
| Edit | Editar | | |
| Add | Añadir (ES) / Agregar (LatAm) | | |
| Close | Cerrar | | |
| Back / Next | Atrás / Siguiente | | `Volver` also common for Back |
| Upload | Subir / Cargar | Uploadear | |
| Download | Descargar | | |
| Share | Compartir | | |
| Password | Contraseña | Password | |
| Email | Correo electrónico | Mail, Email | `correo` alone is common in UI |
| Account | Cuenta | | |
| Retry | Reintentar / Volver a intentarlo | | |
| Required | Obligatorio | Requerido | `Requerido` is common in LatAm; pick one |
| Computer / Mobile | Ordenador / Móvil (ES); Computadora / Celular (LatAm) | | |

## 10. English that may stay
- Brand and product names, code identifiers, file extensions, key names printed on keys.
- Established loanwords such as `app`, `blog`, `chat`, `wifi`, `software`. Write them lowercase in running text.
- Must be translated even though developers often leave them: button labels, `Loading…`, `Dashboard`,
  `Login`, `Email`, `Password`, error messages, empty states, month and day names.

## 11. Review checklist
- [ ] One register (tú or usted) and one region's vocabulary throughout.
- [ ] Every question and exclamation has its opening `¿`/`¡`.
- [ ] No `de el`/`a el` around placeholders; lists built with `Intl.ListFormat`.
- [ ] No agreement that depends on an interpolated value without a `select`.
- [ ] `plural` messages have `one`, `many` and `other`; `0` reads correctly (it is `other`).
- [ ] Sentence case; lowercase months and weekdays; accents kept on capitals; `ñ` intact.
- [ ] Dates, numbers and currency from `Intl` with the user's actual locale.
- [ ] Inclusive-language choice matches the project's glossary.
- [ ] Longest strings tested in narrow layouts.

## 12. Sources
- Unicode CLDR (plural rules, date/number/currency data): https://cldr.unicode.org/
- Real Academia Española (RAE) and Asociación de Academias de la Lengua Española (ASALE):
  Ortografía de la lengua española, Diccionario de la lengua española, Diccionario panhispánico de dudas.
- FundéuRAE (guidance on current usage and loanwords).
- Microsoft Localization Style Guides for Spanish (Spain) and Spanish (Latin America).
- Apple Human Interface Guidelines and Apple localization documentation.
- Google Material Design and Android localization guidelines.
- An agent must not present unverified rules as fact; when unsure, keep the project's existing choice.
