# French (`fr`) locale pack

> **Status:** unreviewed starter — native reviewers wanted.
> If you are a native speaker, please open a pull request that corrects or confirms the rules below.
> Everything below is guidance for an agent localizing UI text into this language. Where a rule is a
> style choice rather than a language fact, say so and defer to the project's own glossary or style guide.

Load this file only when the target locale is `fr` (or a regional variant listed below). The core
workflow, contracts and safety rules live in `../SKILL.md` and `../references/`; this pack adds
only what is specific to the language.

## 1. Locale codes and fallback
- `fr` / `fr-FR` (France) is the usual default; `fr-BE`, `fr-CH` and `fr-CA` fall back to it.
- `fr-CA` (Canada) often deserves its own catalogue: vocabulary differs (`courriel`, `téléverser`) and so
  does spacing before punctuation (section 5). If the project ships one `fr` catalogue, write for France.
- `fr-BE` and `fr-CH` usually share the `fr` catalogue; their number and date formats come from `Intl`.

## 2. Register and voice
- **vous** is the common default in software UI; some consumer products choose **tu**. Take the choice from
  the glossary or existing strings and never mix the two (`vous`/`votre` vs `tu`/`ton`/`ta`/`tes`).
- Buttons and menu items: the infinitive is the common convention (`Enregistrer`, `Annuler`). Some products
  use the imperative (`Enregistrez`); keep whichever the project uses, consistently.

```text
Bad:  Enregistrez | Supprimez le fichier | Annuler   (mixed)
Good: Enregistrer | Supprimer le fichier | Annuler
```

- Errors: neutral, no blame, no exclamation marks. State the problem, then the action.

```text
Bad:  Vous avez saisi un mauvais mot de passe !
Good: Le mot de passe est incorrect. Veuillez réessayer.
```

## 3. Grammar traps in UI strings
Nouns are masculine or feminine; articles, adjectives and past participles agree with them.

```text
Bad:  {type} supprimé.          -> "Image supprimé." (une image)
Good: one key per type ("Fichier supprimé.", "Image supprimée.") or a select on gender (section 4)
```

```text
Bad:  {name} a été ajouté à l'équipe.      (wrong if {name} is a woman or a group)
Good: Membre ajouté : {name}               (label form avoids agreement)
```

- Elision depends on the first sound of the next word (`le`/`l’`, `de`/`d’`), which a placeholder hides.
  Restructure: `Profil de {name}` breaks for names starting with a vowel; prefer `Profil : {name}`.
- Contractions `à + le = au`, `de + le = du` cannot be built around a placeholder. Never write `de le {x}`.
- **ICU apostrophe trap:** in ICU MessageFormat an ASCII `'` directly before `{` or `}` starts quoted
  literal text, so the placeholder is printed as text. Use the typographic apostrophe `’` (U+2019), or
  double the ASCII one (`''`), next to placeholders.

```text
Bad:  Impossible d'ouvrir l'{file}        -> prints "l{file}" literally
Good: Impossible d’ouvrir le fichier {file}
```

- `fichier(s) supprimé(s)`: never use parenthesized plurals; use a `plural` message.
- Inclusive writing (`utilisateur·rice·s`) is a project choice. The Académie française opposes it, and the
  middle dot hurts screen readers. If the glossary does not ask for it, prefer neutral wording
  (`Bienvenue` rather than `Bienvenu(e)`, `les personnes inscrites`).

## 4. Plurals and selects
CLDR cardinal categories for `fr`: **one**, **many**, **other** (checked with Node 26.13, ICU 78.3, CLDR 48).
- `one`: `0`, `1` and decimals below 2 (`1.5` → one). Zero is singular in French: `0 fichier`.
- `many`: exact multiples of a million such as `1000000` and compact millions (`1 M` with `notation:'compact'`); `1000001` is `other`.
  The category exists for the `de` that follows `million` (`1 million de fichiers`).
- `other`: everything else.

```text
{count, plural,
  =0 {Aucun fichier}
  one {# fichier}
  many {# de fichiers}
  other {# fichiers}
}
```

- `=0` is optional; a sentence often reads better than `0 fichier`. The `many` wording above is a
  starting point for a reviewer to confirm. Older runtimes report only `one`/`other`; `many` is then unused.
- Gender select for agreement, with a neutral `other` branch for unknown gender (a style choice):
  `{gender, select, female {Vous êtes inscrite.} male {Vous êtes inscrit.} other {Inscription confirmée.}}`

## 5. Capitalization and punctuation
- Sentence case everywhere; French has no title case. Months and weekdays are lowercase (`samedi 12 décembre`).
- Keep accents on capitals (`État`, `À propos`, `ÉCHEC`); the Académie française recommends it.
- **Space before two-part punctuation (fr-FR):** `:` `;` `!` `?` and inside `« »` take a no-break space so
  they never wrap onto a new line. Common typographic convention in France: U+00A0 before `:` and inside
  guillemets, narrow U+202F before `; ! ?`. Many products use U+00A0 everywhere; follow the project.

```text
Bad:  Supprimer le fichier ?      (normal space: "?" can wrap alone)
Bad:  Supprimer le fichier?       (no space: wrong in fr-FR)
Good: Supprimer le fichier ?     (U+202F, invisible here)
Good: Statut : actif             (U+00A0)
Good: « Brouillon »               (U+00A0 inside guillemets)
```

- `fr-CA`: common Canadian usage (see OQLF) keeps the space before `:` and `« »` but none before `; ! ?`.
- Quotation marks: `« »` first level, `“ ”` second level.
- Ellipsis `…` (U+2026). Ordinals: `1er`, `1re`, `2e`. Percent: `25 %` (no-break space).
- Lists: no comma before `et`: `A, B et C`.

## 6. Length, layout and script
- French text is often noticeably longer than English; test the longest strings in buttons, tabs and tables.
- Characters to cover: `é è ê ë à â î ï ô û ù ü ç œ æ` and their capitals (`É À Ç Œ`).
- Older fonts may lack U+202F; check that it renders as a narrow space, not a missing glyph.
- Never let a line break separate a number from its unit or a word from `?`/`!`: that is what the no-break
  spaces above are for. Do not replace them with normal spaces when cleaning up whitespace.

## 7. Dates, numbers and currency
Never hand-format. Use `Intl.DateTimeFormat`, `Intl.NumberFormat`, `Intl.ListFormat`,
`Intl.RelativeTimeFormat` (or the framework equivalent). Real output for `fr-FR` (Node 26.13, ICU 78.3,
CLDR 48; other versions may differ), date = 12 December 2026, 14:05:

| Call | Output |
|---|---|
| `DateTimeFormat('fr-FR',{dateStyle:'short'})` | `12/12/2026` |
| `DateTimeFormat('fr-FR',{dateStyle:'medium'})` | `12 déc. 2026` |
| `DateTimeFormat('fr-FR',{dateStyle:'long'})` | `12 décembre 2026` |
| `DateTimeFormat('fr-FR',{dateStyle:'full'})` | `samedi 12 décembre 2026` |
| `DateTimeFormat('fr-FR',{timeStyle:'short'})` | `14:05` |
| `NumberFormat('fr-FR').format(1234567.891)` | `1 234 567,891` |
| `NumberFormat('fr-FR',{style:'currency',currency:'EUR'}).format(1234.5)` | `1 234,50 €` |
| `NumberFormat('fr-FR',{style:'percent'}).format(0.25)` | `25 %` |
| `ListFormat('fr-FR').format(['A','B','C'])` | `A, B et C` |
| `RelativeTimeFormat('fr-FR',{numeric:'auto'}).format(-1,'day')` | `hier` |

- Note: `fr-FR` groups thousands with a narrow no-break space (U+202F). In the currency output the grouping
  space is U+202F and the space before `€` is U+00A0. Both are invisible; tests that compare formatted
  strings must use these exact characters (or compare against `Intl` output, not a typed literal).
- `fr-CA` differs: `2026-12-12`, `14 h 05`, grouping with U+00A0, `1 234,50 $`. Do not reuse `fr-FR` patterns.

## 8. Casing, sorting and search
- `'élève'.toUpperCase()` gives `ÉLÈVE`; never strip accents when uppercasing.
- Sort with `Intl.Collator('fr')`. `fr-CA` compares accents from the end of the word, so the order of
  `cote, côte, coté, côté` differs between `fr` and `fr-CA`. Use the user's locale, not a fixed one.
- Search: `Intl.Collator('fr',{sensitivity:'base'})` treats `Élève`/`eleve`, `Ça`/`ca` and `cœur`/`coeur`
  as equal. Users often type without accents, so accent-insensitive search is a sensible default.

## 9. Terminology: common UI terms
Follow the project glossary first. These are widely used choices, not mandates.

| English | Preferred | Avoid | Note |
|---|---|---|---|
| Save | Enregistrer | Sauvegarder | `Sauvegarder` is often kept for backups |
| Cancel | Annuler | | |
| Delete | Supprimer | Effacer | `Effacer` suits clearing a field |
| Settings | Paramètres | Settings | `Réglages` also used on some platforms |
| Sign in / Log in | Se connecter | Se loguer | |
| Sign out / Log out | Se déconnecter | | |
| Sign up | S’inscrire / Créer un compte | | |
| Dashboard | Tableau de bord | Dashboard | |
| Search | Rechercher | Chercher | noun: `Recherche` |
| Loading… | Chargement… | Loading… | `Chargement en cours…` also common |
| Something went wrong | Une erreur s’est produite | | |
| Edit | Modifier | Éditer | `éditer` means "publish" in standard French |
| Add | Ajouter | | |
| Close | Fermer | | |
| Back / Next | Retour / Suivant | | |
| Upload | Importer / Téléverser | Uploader | `Téléverser` is the usual `fr-CA` term |
| Download | Télécharger | | |
| Share | Partager | | |
| Password | Mot de passe | | |
| Email | E-mail / Adresse e-mail | Mail | `fr-CA`: `Courriel` |
| Account | Compte | | |
| Retry | Réessayer | | |
| Required | Obligatoire | Requis | `Requis` is common too; pick one |

## 10. English that may stay
- Brand and product names, code identifiers, file extensions, key names printed on keys.
- `e-mail` is common in France; official terminology bodies (FranceTerme, OQLF) recommend `courriel`.
  Follow the project glossary; for `fr-CA` prefer the OQLF term.
- Must be translated even though developers often leave them: button labels, `Loading…`, `Dashboard`,
  `Login`, `Upload`, error messages, empty states, month and day names.

## 11. Review checklist
- [ ] One register (vous or tu) throughout; buttons all infinitive or all imperative.
- [ ] Every `: ; ! ?` and `« »` has a no-break space (fr-FR) or follows the `fr-CA` rule; no normal spaces there.
- [ ] No ASCII `'` directly before or after `{…}`; typographic `’` or `''` used instead.
- [ ] No article, elision or agreement that depends on an interpolated value.
- [ ] `plural` messages have `one`, `many` and `other`; `0` reads correctly (it is `one`).
- [ ] Sentence case; lowercase months and weekdays; accents kept on capitals.
- [ ] Dates, numbers and currency from `Intl`; tests use the real U+202F / U+00A0 characters.
- [ ] Longest strings tested in narrow layouts.

## 12. Sources
- Unicode CLDR (plural rules, date/number/currency data): https://cldr.unicode.org/
- Académie française (usage, accents on capitals, position on inclusive writing).
- FranceTerme (official French terminology database).
- Lexique des règles typographiques en usage à l’Imprimerie nationale (spacing and punctuation in France).
- Office québécois de la langue française (OQLF): Banque de dépannage linguistique and Grand dictionnaire
  terminologique, for `fr-CA`.
- Microsoft Localization Style Guides for French (France) and French (Canada).
- Apple Human Interface Guidelines and Apple localization documentation.
- Google Material Design and Android localization guidelines.
- ICU User Guide, MessageFormat (apostrophe quoting rules).
