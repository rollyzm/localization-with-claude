# Verification and completeness

The main SKILL.md safety and scope rules take precedence.

# Translation completeness sweep

After localization, search for visible English remnants.

For web UIs, also run the runtime sweep in runtime-leaks.md (`assets/visible-english-sweep.js`) on every route for every role, with dialogs and drawers opened; static search alone misses raw enum values and library defaults.

Search common strings:

```text
Save
Cancel
Delete
Edit
Login
Register
Settings
Profile
Search
Loading
Error
Success
Submit
Continue
Back
Next
```

Do not assume every English string is user-facing.

Classify each remaining occurrence.

---

# Final Checklist

```text
[ ] Existing target-locale translation quality audited
[ ] Literal/machine translations reviewed
[ ] Context errors reviewed
[ ] Terminology consistency checked
[ ] Awkward phrasing and register reviewed
[ ] Flutter localization system identified
[ ] Target locale added
[ ] Flutter user-facing strings translated
[ ] Flutter hard-coded UI strings reviewed
[ ] Laravel locale system identified
[ ] Laravel lang files translated
[ ] Validation messages translated
[ ] Admin panel labels translated
[ ] API user-facing messages reviewed
[ ] Emails translated
[ ] Push notifications translated
[ ] Database system content classified
[ ] User-generated content preserved
[ ] Translation keys preserved
[ ] Placeholders preserved
[ ] Brand names handled correctly
[ ] URLs/API identifiers preserved
[ ] Date formatting reviewed
[ ] Time formatting reviewed
[ ] Number formatting reviewed
[ ] Currency formatting reviewed
[ ] Target-script characters verified
[ ] Search/casing issues reviewed (locale-sensitive casing)
[ ] JSON/ARB/PHP syntax validated
[ ] Remaining English UI strings reviewed
[ ] Flutter analyze checked
[ ] Laravel tests checked where possible
[ ] Locale pack review checklist run (locales/<code>.md, section 11)
```

---

## Evidence-based QA gate
Record each check separately with command/test case, scope, version, environment, exit code, findings and evidence path. PASS only if executed and passed; static checks do not certify runtime or linguistic quality. REVIEW REQUIRED for heuristic results; NOT RUN for unavailable tests; NOT APPLICABLE with reason. No arbitrary coverage score.

| Check | How to verify |
|---|---|
| Strict resources | JSON/ARB duplicate key detection, syntax and key parity; PHP syntax with php -l; use trusted native parsers for YAML/XML/PO/strings catalogs. Check null/blank/type mismatch. |
| Placeholder / message | Compare named args and metadata, positional types, escaping, ICU grammar with framework compiler, branch behavior, HTML/XML/link structure. Test 0/1/2/many, edge and long values. |
| Untranslated/unused | Same-value and hard-coded candidates; inspect runtime fallback, dynamic keys and screen inventory. Intentional exceptions documented. |
| Linguistic quality | Source/target/context review, glossary, spelling, register, semantic equivalence and high-risk text approval. |
| Locale lifecycle | Target, source, every supported locale smoke tests, switch/restart, unsupported and regional tags, fallback, SSR hydration, cached data and queued jobs. |
| Numeric/date/money | Input parsing, round trip, boundaries, canonical storage, exact amounts, locale/timezone independence and calendar UI. |
| API / DB regression | Contract tests for old/new clients, no machine identifier changes, fixtures, migration dry-run/rollback/idempotency if relevant, auth/payment invariant. |
| UI / accessibility | Smallest supported viewport, long text, 200% scaling/zoom where supported, landscape, keyboard, error/empty/loading/offline states, screen reader, visual diffs. |
| Notifications/integrations | Mocks/sandbox only, localized templates, segmentation, recipient locale, maps/payment/SDK, third-party limitations. |
| Documents / SEO | Render local fixtures, inspect fonts/layout/totals/headers, export/import round-trip, metadata and locale routes. |
| Unicode/search | UTF-8, NFC candidates, locale-sensitive casing, collation/search/sort, no identity mutation. |
| Security & scope | Git diff review, no secret output, no unwanted dependency/lockfile/schema/UGC changes, no deployment or production writes. |

## Execution safety
- Inspect package scripts, composer scripts, test setup, .env/test configuration without printing secrets. Only run trusted commands in sandbox/local environment with fake integrations and disposable DB. Project tests can execute arbitrary code or external calls. If isolation cannot be confirmed, do not run; mark NOT RUN.
- Flutter: version, configured `flutter gen-l10n`, `flutter analyze`, targeted `flutter test`, optionally local build; `flutter pub get` only if needed, network/dependency policy permits, lockfile reviewed. Laravel: PHP lint, targeted `php artisan test` / existing PHPUnit/Pest suite after confirming test DB and fakes; do not run cache clear/optimize clear against shared or production environment. Web: existing lint/typecheck/unit/integration/E2E/build scripts as applicable. Native: existing resource/build/lint/test tooling. Never run migrate:fresh, db:wipe or broad destructive cleanup for localization.
- Compare before and after results, not just exit codes. Report pre-existing failures separately. Add targeted regressions for defects found where in scope. Keep existing snapshots unless actual intended localization changes reviewed. Test both old and new locales.

## Bundled static scripts
Run from skill folder, supplying explicit resource paths. Python standard library only. `audit_translations.py` compares strict JSON/ARB maps (nested object keys represented as JSON-pointer-like paths), reports key and type differences, blank targets, same-value candidates, basic argument tokens, ARB placeholder metadata and Unicode warnings. `check_placeholders.py` filters to placeholder/metadata findings plus parse errors. `scan_project.py` scans likely source files for heuristic UI literal, mojibake and normalization candidates without exposing string values. Use `--help`. These are not full ICU/HTML/PHP parsers or language classifiers; do not claim coverage beyond their supported inputs. Native validation remains mandatory.

## CI integration
- Start with explicit resource pairs and test fixtures; run the script in existing CI, fail on exit 1/2, review warnings. Do not change CI or install tooling unless scoped. Source and target locale paths must be configuration, not guessed. Record baselines; never suppress new defects wholesale. For each intentional exception record path/key, reason and reviewer. For dynamic keys keep allowlist reviewed by maintainers.
- Report denominator for each metric: source key count, nonblank target matching keys, missing/blank/extra, invalid/unchecked resources, screen inventory and tests run. Key coverage is structural, not language or runtime coverage. See assets/report.md.
