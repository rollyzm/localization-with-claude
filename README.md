<p align="center">
  <img src="docs/banner.png" alt="No English left." width="820">
</p>

<h1 align="center">localization-with-claude</h1>

<p align="center">
  <b>No English left.</b><br>
  A Claude Code skill that localizes your app into any language, then finds the English your translation files swear isn't there.
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-0F2747"></a>
  <img alt="Agent Skill" src="https://img.shields.io/badge/Agent%20Skill-Claude%20Code%20%7C%20Codex%20%7C%20Cursor-1387B7">
  <img alt="Language packs" src="https://img.shields.io/badge/language%20packs-9-1387B7">
  <a href="https://github.com/rollyzm/localization-with-claude/actions/workflows/tests.yml"><img alt="tests" src="https://github.com/rollyzm/localization-with-claude/actions/workflows/tests.yml/badge.svg"></a>
</p>

---

## Your app is 100% translated. It's still showing English.

This is a real run on a production Next.js app (names changed):

```text
$ npm run i18n:keys
tr: 3850/3850 keys (100.0% coverage)       ✓ every key translated
$ node verify-icu.mjs
errors=0                                     ✓ every message parses
```

Then we logged in as an ordinary member instead of the admin and looked at the screen:

| What the user saw | Where it came from |
|---|---|
| `Durum: active` | `{user.planStatus}` rendered straight from the API, made to look intentional by CSS `capitalize` |
| `check_order_status` | an English example value in a form placeholder, "too technical" to translate |
| `Deleted Agent` | `{agent?.name \|\| "Deleted Agent"}`, while the translated key sat one line above |
| `user` | a role enum printed in a badge |
| `pending`, `completed` | payment and appointment statuses in five more tables |

None of these go through a translation catalogue, so no key checker can see them. A fallback to the source language hides the rest. This skill is built around that gap: it translates properly **and** then hunts what static checks cannot see, per role, on the rendered page.

## What it does

1. **Discovers** your stack (React/Next.js, Vue, Angular, Flutter, Laravel, iOS/Android, plain JS/PHP), its i18n library, source and target locales, fallback chain, routes, roles and text sources.
2. **Translates by meaning** with a language pack: register, grammar around `{placeholders}`, plural categories, punctuation, length, RTL, dates and currency through `Intl`.
3. **Keeps contracts intact**: keys, IDs, enum values, routes, API fields, placeholders and ICU selectors stay exactly as they are. User content, production data and deploys are off-limits unless you say so.
4. **Hunts leaks**: raw enum values, `||` fallbacks, example placeholders, UI-kit default labels, hand-formatted dates and numbers, static page titles. It sweeps every route as every role, with drawers and dialogs opened.
5. **Proves it**: every check is reported as PASS, FAIL, NOT RUN or REVIEW REQUIRED, with commands and exit codes. Key counts never pass as "100% localized".

## Install

**Claude Code (plugin)**

```text
/plugin marketplace add rollyzm/localization-with-claude
/plugin install app-localizer@app-localizer
```

**Claude Code (plain skill)**: copy `skills/localize` to `~/.claude/skills/localize` (all projects) or `.claude/skills/localize` (one project).

**Codex, Cursor, Gemini CLI and other Agent Skills hosts**: copy `skills/localize` into that tool's skills folder. `AGENTS.md` points agents that read it to the skill.

## Use it

```text
Localize this app into German. Keep the existing French, don't touch API or DB contracts, and prove it.
```
```text
Audit only: review our Japanese translations and list every string a user can still see in English.
```
```text
We just added Arabic. Check RTL, plurals and bidi around emails and order numbers on every screen.
```

In Claude Code you can also call it directly: `/app-localizer:localize` (plugin) or `/localize` (plain skill).

## Language packs

Each pack covers register, grammar traps around interpolated values, CLDR plural categories, punctuation, length and script, real `Intl` outputs for dates, numbers and currency, casing and search, a UI term table and a review checklist.

| Pack | Status |
|---|---|
| Turkish `tr` | used in production on a real app |
| German `de` · French `fr` · Spanish `es` · Brazilian Portuguese `pt-BR` | starter, **native reviewers wanted** |
| Arabic `ar` · Russian `ru` · Japanese `ja` · Simplified Chinese `zh-CN` | starter, **native reviewers wanted** |
| anything else | core rules + [`_template.md`](skills/localize/locales/_template.md); language judgements marked REVIEW REQUIRED |

Starter packs are clearly marked as unreviewed, and the skill treats your own glossary and style guide as the authority over them. Native speakers can review one in a single sitting: see [CONTRIBUTING.md](CONTRIBUTING.md).

## The leak list

The patterns from [`runtime-leaks.md`](skills/localize/references/runtime-leaks.md), each one found in a codebase that passed its key checks:

1. **Raw machine values**: `{item.status}` shows `active`; CSS `capitalize` disguises it as a label.
2. **Hard-coded fallbacks**: `|| "Unknown"`, `?? "Deleted Agent"`, `: "N/A"`.
3. **Example placeholders**: `order_id`, `https://api.example.com/...` (localize them within the field's validation rule).
4. **UI-kit defaults**: theme menus, pickers, pagination and "No results" in the library's English unless you pass labels.
5. **Text built in code**: weekday names, "2 min ago", `{count}` instead of `{count, number}`, static `metadata.title`.
6. **Third-party data**: provider categories and genders shown as-is.
7. **Key-shape collisions**: adding `status.active` where `status` is already a string.

Plus three test-harness traps that hide leaks during QA: filling a form before hydration submits it as `GET /login?`, a second dev origin that never hydrates, and non-ASCII test data mangled by the shell.

## Bundled tools

Standard-library Python, no network, read-only. Tested on Python 3.10 and 3.13 in CI.

```bash
python3 skills/localize/scripts/audit_translations.py en.json de.json   # key parity, types, blanks, same-as-source
python3 skills/localize/scripts/check_placeholders.py en.json de.json   # placeholder and ARB metadata contracts
python3 skills/localize/scripts/scan_project.py ./my-app --output scan.json  # hard-coded literal and mojibake candidates
```

[`visible-english-sweep.js`](skills/localize/assets/visible-english-sweep.js) runs inside a page (DevTools or any browser automation) and lists leftover English in visible text, placeholders, `aria-label`, `title` and `alt`.

## Honest limits

- The scripts are heuristics. They don't parse full ICU, PHP, YAML or XML and don't judge language quality; the skill requires your framework's own parser and a human or native review for that.
- Framework guidance for Flutter and Laravel has not yet been exercised on a real project in this repo's validation. The Next.js path has.
- Starter language packs were written without native review. They say so at the top.

## Contributing

Native speakers: a review of one pack is the single most useful contribution. Found English the skill missed? Open a [leak report](https://github.com/rollyzm/localization-with-claude/issues/new?template=leak-report.yml). Details in [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) © 2026 OKUTECH. Built by [OKUTECH](https://okutech.com.tr) in Bursa, Türkiye, while shipping a Turkish-first product.

This is a community project. It is not made, endorsed or supported by Anthropic. Claude and Claude Code are trademarks of Anthropic.

<p align="center"><a href="README.tr.md">Türkçe</a></p>
