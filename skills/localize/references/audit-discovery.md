# Project discovery and hard-coded strings

The main SKILL.md safety and scope rules take precedence.

# Localization audit

Before editing, inspect the project.

Identify:

- Flutter localization implementation
- Laravel localization implementation
- hard-coded strings
- validation messages
- API error messages
- notification text
- email templates
- Blade templates
- admin panel labels
- database-backed content
- seeded content
- CMS content
- date/time formatting
- number/currency formatting
- locale detection
- timezone assumptions

Create a localization map:

```text
Flutter
Laravel
Database
Emails
Notifications
API
Admin
```

---

# Search for existing localization

## Flutter

Look for:

```text
lib/l10n/
lib/localization/
lib/translations/
assets/translations/
assets/lang/
assets/i18n/
```

Look for packages:

```text
flutter_localizations
intl
easy_localization
slang
get
flutter_i18n
```

Look for patterns:

```dart
AppLocalizations.of(context)
.tr
context.tr
Locale(...)
Intl.message(...)
```

Determine the existing localization architecture before adding another one.

Do not introduce a second localization system unnecessarily.

---

## Laravel

Inspect:

```text
lang/
resources/lang/
resources/views/
app/
config/app.php
```

Look for:

```php
__()
trans()
Lang::get()
@lang
```

Inspect framework version and existing locale structure.

Typical locales:

```text
lang/en/
lang/<target>/
```

or:

```text
resources/lang/en/
resources/lang/<target>/
```

Check:

```php
'locale'
'fallback_locale'
```

---

# Hard-coded string detection

Search Flutter:

```text
Text(
title:
label:
hintText:
helperText:
errorText:
SnackBar
AlertDialog
showDialog
Tooltip
AppBar
BottomNavigationBar
NavigationDestination
```

Search Laravel/PHP:

```text
return response()->json
throw ValidationException
withErrors
session flash messages
Blade visible text
Filament labels
Nova labels
mail templates
notifications
```

Classify hard-coded strings into:

### User-facing

Must be localized.

### Developer-facing

Usually keep in English.

Examples:

```text
log messages
exception internals
debug comments
variable names
```

### API contract

Do not translate keys.

Example:

```json
{
  "success": false,
  "message": "Invalid credentials"
}
```

Translate only:

```text
Invalid credentials
```

Do not rename:

```text
success
message
```

---

## Surface inventory and evidence
- Inspect manifests/lockfiles/workspaces, git-tracked files and relevant untracked resources (without reading secrets), routes, permissions, roles, templates, runtime-generated strings and remote-controlled features. Exclude generated, dependencies, vendor and build outputs from broad scans; inspect vendor overrides when relevant. Do not follow symlinks outside the authorized repo.
- Map each route/screen to role, platform, component, states (loading/empty/error/success/offline/denied/expired), text origin, locale and test evidence. Include authentication, onboarding, settings, search, payments, cancellation, refunds, permissions, account deletion, support and background flows.
- Scan actual UI literals, translation calls, concatenation, interpolation, enum label maps, form metadata, errors, ARIA/semantics, charts and embedded assets. Compare source and target keys by namespace; inspect duplicates, missing, empty, extra, identical and unused candidates. Dynamic keys, fallback and server-provided keys need manual resolution. Never delete a key on regex evidence alone.
- For each defect record exact file/key/line, example screen, intended meaning, severity and proposed correction. Review screenshots at baseline; compare after, including other locales. Avoid collecting real customer PII in screenshots or fixtures.
- For third-party or inaccessible surfaces record control boundary, owner, evidence and NOT RUN/REVIEW REQUIRED. No claim of full coverage without an explicit inventory denominator.
