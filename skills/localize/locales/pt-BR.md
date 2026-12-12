# Brazilian Portuguese (`pt-BR`) locale pack

> **Status:** unreviewed starter — native reviewers wanted.
> If you are a native speaker, please open a pull request that corrects or confirms the rules below.
> Everything below is guidance for an agent localizing UI text into this language. Where a rule is a
> style choice rather than a language fact, say so and defer to the project's own glossary or style guide.

Load this file only when the target locale is `pt-BR` (or a regional variant listed below). The core
workflow, contracts and safety rules live in `../SKILL.md` and `../references/`; this pack adds
only what is specific to the language.

## 1. Locale codes and fallback
- This pack is for `pt-BR` (Brazil). It is **not** for `pt-PT` (Portugal), which differs in vocabulary,
  grammar, plural rules and formats. The two must never be mixed in one catalogue.
- In CLDR, plain `pt` means Brazilian Portuguese; `pt-PT` is the separate European locale. Before writing to a
  project's `pt` file, read a few strings to see which variant it actually holds.
- If the project needs both, keep `pt-BR` and `pt-PT` as separate catalogues. Do not let `pt-PT` fall back
  to `pt-BR` silently for whole screens; untranslated keys mixed with the other variant read as errors.

| Difference | pt-BR | pt-PT |
|---|---|---|
| Address | `você` (verbs in 3rd person) | often `tu`, or impersonal forms |
| Progressive | gerúndio: `Carregando…` | `a` + infinitive: `A carregar…` |
| Screen / file / user | `tela` / `arquivo` / `usuário` | `ecrã` / `ficheiro` / `utilizador` |
| Mobile phone / download | `celular` / `baixar` | `telemóvel` / `transferir` |
| Possessive | `seu e-mail` (article optional) | `o seu e-mail` |

## 2. Register and voice
- **você** is the standard address in Brazilian software UI. Formal `o senhor`/`a senhora` reads stiff in UI;
  use it only if the project already does.
- `você` takes `seu`/`sua` and 3rd-person verbs. Mixing in `tu`/`te`/`teu` forms is a common error in UI text.

```text
Bad:  Você pode alterar teu e-mail. Te enviamos um código.
Good: Você pode alterar seu e-mail. Enviamos um código para você.
```

- Buttons and menu items: the infinitive is the common convention (`Salvar`, `Cancelar`, `Tentar novamente`).
  Instructions use the imperative: `Digite seu e-mail`, `Selecione um arquivo`.
- Avoid *gerundismo* (`vamos estar enviando`); write `enviaremos` or `vamos enviar`.
- Errors: neutral, no blame, say what to do next.

```text
Bad:  Você digitou a senha errada!
Good: Senha incorreta. Tente novamente.
```

## 3. Grammar traps in UI strings
Nouns are masculine or feminine; articles, adjectives and participles agree with them.

```text
Bad:  {type} excluído.          -> "Pasta excluído." (a pasta)
Good: one key per type ("Arquivo excluído.", "Pasta excluída.") or a gender select (section 4)
```

- Prepositions contract with articles (`de + o = do`, `em + a = na`, `a + a = à`), so the preposition
  depends on the gender of the interpolated noun. Restructure into a label form.

```text
Bad:  Abrir no {app}  |  Configurações do {item}
Good: Abrir com: {app}  |  Configurações: {item}
```

- Possessive with names: `Perfil de {name}` is safe. Never use an English-style `{name}'s`.
- Do not build sentences from fragments; adjective position and word order differ from English.
- Gender-neutral wording is a project choice. When the glossary says nothing, prefer forms that avoid the
  issue (`Boas-vindas` instead of `Bem-vindo(a)`). Do not introduce `x`, `@` or `-e` endings on your own.

## 4. Plurals and selects
CLDR cardinal categories for `pt-BR`: **one**, **many**, **other** (checked with Node 26.13, ICU 78.3, CLDR 48).
- `one`: `0`, `1` and decimals below 2 (`0.5`, `1.5`). Zero is singular in this rule set.
- `many`: exact multiples of a million such as `1000000` and compact millions (`1 mi` with `notation:'compact'`); `1000001` is `other`.
  The category exists for the `de` that follows `milhão` (`1 milhão de arquivos`).
- `other`: everything else.
- `pt-PT` differs: there `0` and `1.5` are `other`. One more reason not to share a catalogue.

```text
{count, plural,
  =0 {Nenhum arquivo}
  one {# arquivo}
  many {# de arquivos}
  other {# arquivos}
}
```

- Because `0` falls into `one` (`0 arquivo`), an explicit `=0` branch is a common choice in UI text.
  The `many` wording is a starting point for a reviewer to confirm. Older runtimes report only
  `one`/`other`; `many` is then unused.
- Gender select with a neutral `other`:
  `{gender, select, female {Bem-vinda} male {Bem-vindo} other {Boas-vindas}}`.

## 5. Capitalization and punctuation
- Sentence case everywhere; Portuguese has no title case.
- Months and weekdays are lowercase (`sábado, 12 de dezembro`), as set by the 1990 Orthographic Agreement.
- Keep accents on capitals (`ATENÇÃO`, `Configurações`).
- No space before `: ; ! ?`. Ellipsis `…` (U+2026). Ordinals: `1º`, `1ª`.
- Quotation marks: `“ ”` is the common choice in Brazil (`« »` is more common in Portugal). Follow the project.
- Lists: no comma before `e`: `A, B e C`.
- `e-mail` is written with a hyphen and lowercase in running text.

## 6. Length, layout and script
- Portuguese text is often noticeably longer than English; test the longest strings in buttons, tabs and tables.
- Characters to cover: `á â ã à é ê í ó ô õ ú ü ç` and their capitals. (`ü` is no longer used in standard
  spelling since the Orthographic Agreement but may appear in names.)
- Never drop the tilde or cedilla in UI text (`não`, `ação`, `configuração`).

## 7. Dates, numbers and currency
Never hand-format. Use `Intl.DateTimeFormat`, `Intl.NumberFormat`, `Intl.ListFormat`,
`Intl.RelativeTimeFormat` (or the framework equivalent). Real output for `pt-BR` (Node 26.13, ICU 78.3,
CLDR 48; other versions may differ), date = 12 December 2026, 14:05:

| Call | Output |
|---|---|
| `DateTimeFormat('pt-BR',{dateStyle:'short'})` | `12/12/2026` |
| `DateTimeFormat('pt-BR',{dateStyle:'medium'})` | `12 de dez. de 2026` |
| `DateTimeFormat('pt-BR',{dateStyle:'long'})` | `12 de dezembro de 2026` |
| `DateTimeFormat('pt-BR',{dateStyle:'full'})` | `sábado, 12 de dezembro de 2026` |
| `DateTimeFormat('pt-BR',{timeStyle:'short'})` | `14:05` |
| `NumberFormat('pt-BR').format(1234567.891)` | `1.234.567,891` |
| `NumberFormat('pt-BR',{style:'currency',currency:'BRL'}).format(1234.5)` | `R$ 1.234,50` |
| `NumberFormat('pt-BR',{style:'currency',currency:'BRL'}).format(-1234.5)` | `-R$ 1.234,50` |
| `NumberFormat('pt-BR',{style:'percent'}).format(0.25)` | `25%` |
| `NumberFormat('pt-BR',{notation:'compact'}).format(1200000)` | `1,2 mi` |
| `ListFormat('pt-BR').format(['A','B','C'])` | `A, B e C` |
| `RelativeTimeFormat('pt-BR',{numeric:'auto'}).format(-1,'day')` | `ontem` |

- Note: the space after `R$` and in `1,2 mi` is a no-break space (U+00A0), not a normal space.
- `pt-PT` gives `12/12/26`, `1234,50 €` and `dentro de 3 horas` (pt-BR: `em 3 horas`). Always pass the
  user's actual locale; never reuse one variant's patterns for the other.

## 8. Casing, sorting and search
- Upper/lowercase needs no special mapping; `toUpperCase()` keeps accents (`ação` → `AÇÃO`).
- Sort with `Intl.Collator('pt-BR')`: accented letters and `ç` sort with their base letter
  (`ábaco, abelha, acaso, açúcar, avião`). Never sort with `<` on code points.
- Search: `Intl.Collator('pt-BR',{sensitivity:'base'})` treats `ç`/`c` and `ã`/`a` as equal. Users often
  type without accents, so accent-insensitive search is a sensible default.

## 9. Terminology: common UI terms
Follow the project glossary first. These are widely used pt-BR choices, not mandates. The "Avoid" column
lists pt-PT terms where they differ: correct in Portugal, wrong in a pt-BR catalogue.

| English | Preferred | Avoid | Note |
|---|---|---|---|
| Save | Salvar | Guardar (pt-PT) | |
| Cancel | Cancelar | | |
| Delete | Excluir | Eliminar (pt-PT) | `Apagar` is also common |
| Settings | Configurações | Definições (pt-PT) | `Ajustes` also used on some platforms |
| Sign in / Log in | Entrar / Fazer login | Iniciar sessão (pt-PT), Logar | |
| Sign out / Log out | Sair | Terminar sessão (pt-PT), Deslogar | |
| Sign up | Cadastrar-se / Criar conta | Registar-se (pt-PT) | |
| Dashboard | Painel | Dashboard | |
| Search | Pesquisar / Buscar | | both common; pick one |
| Loading… | Carregando… | A carregar… (pt-PT) | |
| Something went wrong | Ocorreu um erro | | informal products: `Algo deu errado` |
| Edit | Editar | | |
| Add | Adicionar | | |
| Close | Fechar | | |
| Back / Next | Voltar / Próximo | Seguinte (pt-PT) | `Avançar` also common for Next |
| Upload | Enviar / Fazer upload | Carregar (pt-PT) | |
| Download | Baixar / Fazer download | Transferir (pt-PT) | |
| Share | Compartilhar | Partilhar (pt-PT) | |
| Password | Senha | Palavra-passe (pt-PT) | |
| Email | E-mail | Email, Mail | |
| Account | Conta | | |
| User | Usuário | Utilizador (pt-PT) | |
| File / Screen | Arquivo / Tela | Ficheiro / Ecrã (pt-PT) | |
| Retry | Tentar novamente | | |
| Required | Obrigatório | | |

## 10. English that may stay
- Brand and product names, code identifiers, file extensions, key names printed on keys.
- Loanwords common in Brazilian software: `login` (noun), `upload`, `download`, `link`, `app`, `site`,
  `e-mail`. Using them is a convention, not a requirement; follow the glossary.
- Must be translated even though developers often leave them: button labels, `Loading…`, `Dashboard`,
  `Settings`, `Password`, error messages, empty states, month and day names.

## 11. Review checklist
- [ ] Every string is pt-BR: no `ecrã`, `ficheiro`, `utilizador`, `A carregar…`, `Guardar`.
- [ ] `você` with `seu`/`sua` throughout; no `tu`/`te`/`teu` mixed in.
- [ ] No preposition + article contraction that depends on an interpolated value.
- [ ] `plural` messages have `one`, `many` and `other`; `0` reads correctly (it is `one`), or `=0` covers it.
- [ ] Sentence case; lowercase months and weekdays; tilde, cedilla and accents intact.
- [ ] Dates, numbers and currency from `Intl` with `pt-BR`; tests use the real U+00A0 after `R$`.
- [ ] Longest strings tested in narrow layouts.

## 12. Sources
- Unicode CLDR (plural rules, date/number/currency data): https://cldr.unicode.org/
- Academia Brasileira de Letras (ABL) and its Vocabulário Ortográfico da Língua Portuguesa (VOLP).
- Acordo Ortográfico da Língua Portuguesa de 1990 (current spelling, lowercase months).
- Microsoft Localization Style Guides for Portuguese (Brazil) and Portuguese (Portugal).
- Apple Human Interface Guidelines and Apple localization documentation.
- Google Material Design and Android localization guidelines.
- An agent must not present unverified rules as fact; when unsure, keep the project's existing choice.
