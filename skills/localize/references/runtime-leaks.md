# English that key coverage misses (runtime leaks)

Field lessons from a real Next.js + next-intl localization (target: Turkish) that reached 100% key parity and passed strict ICU checks, yet still showed English to users. Each pattern below survived the static checks. Look for all of them before reporting a surface as done.

## Why 100% key coverage is not a fully localized UI
- A source-locale fallback underlay (missing target key → English value) hides gaps instead of failing. Parity scripts compare catalogues; they cannot see text that never goes through a catalogue.
- Admin and member accounts see different screens, states and empty states. A sweep done only as admin (or only with seeded data) misses what the other role sees. Sweep **per role**, with an empty account **and** with data.
- First-run flows (onboarding, empty dashboards, trial banners) are seen once per account; create a fresh test user to see them.

## Leak patterns and fixes

### 1. Raw machine values rendered as text
API enums printed directly: `{purchase.status}`, `{trunk.status}`, `{user.role}`, `{user.planStatus}`, `{tx.status}`. The user sees `active`, `pending`, `completed`, `user`.
- Often disguised by CSS `capitalize`, so `active` looks like a deliberate "Active" label in English review.
- Fix: map through a label namespace with a guarded fallback, keep the raw value for logic and styling:
  ```tsx
  const sl = useTranslations("common.statusLabel");
  const statusLabel = (s?: string) => (s && sl.has(s) ? sl(s) : s ?? "");
  <Badge tone={statusTone(item.status)}>{statusLabel(item.status)}</Badge>
  ```
  Read the model's enum (e.g. Mongoose `enum: [...]`, DB check constraint, TS union) to build the full key list; do not guess from one screen.
- Drop `capitalize` / `uppercase` on translated labels: it title-cases every word and depends on `lang` for locale casing (Example (Turkish): `İptal Edildi`, i/İ). Write the casing into the translation.
- Search: `\{[\w?.]+\.(status|type|role|direction|state|kind|mode|category|priority|outcome|channel|source|method|interval|provider|platform)\}` in JSX/templates, excluding `className=`, `key=`, `value=`, `tone=` props.

### 2. Hard-coded fallbacks in expressions
`{agent?.name || "Deleted Agent"}`, `?? "Unknown"`, `: "N/A"`, default params `label = "Untitled"`. Frequently the right key already exists in the same file (used on the line above). Search `\|\| "[A-Z]`, `\?\? "[A-Z]`, `: "[A-Z][a-z]+ ` in components.

### 3. Example values in placeholders
Identifier-shaped examples stay English after translation because they "look technical": `check_order_status`, `order_id`, `https://api.example.com/orders/status`. They are examples for the user, not contracts.
- Localize them, but respect the field's validation: if the name must match `^[a-zA-Z][a-zA-Z0-9_]*$`, use an ASCII transliteration of the target words. Example (Turkish): `siparis_durumu_sorgula`, `siparis_no`, not `sipariş_no`.
- Keep real protocol examples as-is (`Authorization`, `Bearer …`, header names, HTTP methods).
- Find them: in the target catalogue, list `*Placeholder` values that are pure ASCII and equal to the source value.

### 4. UI-kit / library default labels
A vendored or third-party component (theme menu, date picker, pagination, file upload, combobox "No results") renders its own English defaults unless labels are passed as props. Grep the component's prop types for `labels`, `messages`, `locale`, `aria*Label`, `emptyText`, and pass translated values.

### 5. Text built outside the catalogue
- Weekday/month names, "2 min ago", percentages and counts hand-formatted in code: use `Intl.DateTimeFormat`, `Intl.RelativeTimeFormat`, `Intl.NumberFormat` with the active locale.
- Numbers inside messages: `{count}` prints `5000`; `{count, number}` prints it with the locale's grouping (Example (Turkish): `5.000`). Use the typed ICU argument for prices, limits and quotas.
- Summary cards / stats keyed by English titles from the API: map by a stable id (or icon id) to a translation key.
- Page `<title>` / metadata in layout files with static `metadata = { title: "Login" }`: switch to `generateMetadata` reading the locale.

### 6. Third-party data fields
Provider data shown to users (voice `category: "premade"`, `gender: "female"`, plan names from a gateway) is vendor-owned. Map known values with a guarded fallback; mark the rest REVIEW REQUIRED instead of inventing labels.

### 7. Key-shape collisions
Adding a map under a key that is already a string (`common.status` = "Status") breaks the catalogue or silently shadows. Pick a new sibling (`common.statusLabel.*`). Run the strict parser after every catalogue edit.

## Runtime sweep (per role)
Log in as each role, visit every route, and collect visible text plus `placeholder`, `aria-label`, `title`, `alt`. Flag English stop-words and snake_case tokens. Use `assets/visible-english-sweep.js` inside the page (any browser automation that can evaluate JS). It reads only the current state: open create/edit drawers, dialogs, tabs and empty states too (an English placeholder in a "New tool" drawer is invisible to a route-level sweep). It is a heuristic: brand names, protocol terms and user data will match and must be classified, not auto-fixed.

## Test-harness traps seen while sweeping
- **Wait for hydration before filling a form.** On a client-rendered login form, typing and pressing Enter before React hydrates submits the native form as `GET /login?` (credentials can land in the URL and logs). Wait for the framework to attach (e.g. a `__react*` property on the form) before acting.
- **Two sessions via `localhost` and `127.0.0.1`.** Separate origins keep separate `localStorage`, but Next.js 15+/16 dev blocks dev resources from a non-configured origin (`allowedDevOrigins`), so the second origin never hydrates. Either add the origin to `allowedDevOrigins` (dev only, restart) or use one origin and switch accounts.
- **Non-ASCII through a shell.** Non-ASCII JSON in inline `curl -d` arguments from Git Bash / PowerShell 5.1 on Windows can be stored as mojibake (Example (Turkish): `Yönetici` became `Y�netici`). Send target-language test data from a UTF-8 script file (Node `fetch`, Python) instead of inline shell arguments, then read it back to verify.
