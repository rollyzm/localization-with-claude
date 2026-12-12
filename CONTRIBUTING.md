# Contributing

The most valuable contributions are **native-speaker reviews of language packs** and **new leak patterns**.

## Review or add a language pack
1. Copy `skills/localize/locales/_template.md` to `skills/localize/locales/<code>.md` (BCP 47 code, e.g. `it`, `pt-PT`, `ko`), or open an existing pack.
2. Fill every section. State language facts as facts and style conventions as conventions. Verify dates, numbers, currency and plural categories with `Intl` / CLDR instead of memory.
3. Set the status line: keep "unreviewed starter" until at least one native speaker has reviewed it; then write "reviewed by N native speakers" and add your GitHub handle to the pack's sources section if you like.
4. Add the code to the language list in `skills/localize/SKILL.md` (frontmatter description and "Pick the language pack first") and to the table in `README.md`.

## Report a leak pattern
Open a "Leak the skill missed" issue, or add it to `skills/localize/references/runtime-leaks.md` with: the pattern, why static checks miss it, a search pattern, and the fix.

## Rules
- Keep the guardrails in `SKILL.md`. Contributions that weaken contract, privacy or production-safety rules will not be merged.
- No real product names, customer data or screenshots of private apps in examples.
- Scripts stay standard-library Python with no network access. Run `python -m unittest discover -s tests -v` in `skills/localize` and `python .github/check_links.py` before opening a PR.
