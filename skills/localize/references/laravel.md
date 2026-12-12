# Laravel, PHP and admin localization

The main SKILL.md safety and scope rules take precedence. Target-language versions of these examples
(auth, validation, attributes, admin terms) are in the locale pack; example:
[Turkish](../locales/tr/examples.md).

# Laravel language files

Create or update target-language files in the existing structure, e.g. `lang/<target>/auth.php`
mirroring `lang/en/auth.php`. Preserve keys exactly; translate values; keep `:seconds`-style
placeholders.

```php
// lang/<target>/auth.php

return [
    'failed' => '<target text>',
    'password' => '<target text>',
    'throttle' => '<target text> :seconds <target text>',
];
```

---

## Validation messages

Translate validation messages naturally, with `:attribute` and other placeholders intact:

```text
The :attribute field is required.
The :attribute must be a valid email address.
```

Also localize attribute names when appropriate:

```php
'attributes' => [
    'email' => '<target: email address>',
    'password' => '<target: password>',
    'phone' => '<target: phone number>',
],
```

---

# Laravel locale configuration

Review:

```text
config/app.php
.env
middleware
user preference
Accept-Language handling
```

Potential settings:

```env
APP_LOCALE=<target>
APP_FALLBACK_LOCALE=en
```

Do not force the target language globally if the application is intended to remain multilingual
unless explicitly requested.

For target-language-first apps, propose the target as default and retain the established fallback
policy; change defaults only if explicitly in scope.

---

# Filament / admin panel

If Filament exists, inspect:

```text
Resources
Pages
Widgets
Actions
Forms
Tables
Navigation groups
Notifications
```

Translate user-facing labels via existing localization resources, for example add `ui.name` with the
target value if this is the correct domain meaning. For an existing key, reuse it.

```php
->label('Name')
```

to:

```php
->label(__('ui.name'))
```

Translate:

```text
Create
Edit
Delete
Save
Cancel
View
Search
Filter
Export
Import
```

Use natural admin terminology from the locale pack and project glossary.

Do not rename database fields.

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

## Framework and package coverage
- Detect Laravel/PHP version from composer.lock and configuration; use existing lang path and JSON/PHP resource style. Inspect translation overrides in `lang/vendor` or version-specific path, Filament/Nova/Livewire/Inertia, auth/password reset, pagination, form requests, enums, custom rules, validation `attributes`, `values`, custom error bags, policies, notification and mail templates, scheduled jobs and console output that reaches users. No vendor edits; use supported override mechanisms.
- Maintain named route, API and enum values. If English literals are used as JSON translation keys, preserve the English key even after the target value changes. Use `__()`, `trans()`, `@lang`, `trans_choice()` or existing abstractions in display contexts only. Avoid unescaped output. Review dynamic translations and fallback misses.
- Do not switch app default language or `.env` secrets blindly. For multilingual apps define precedence for persisted preference, explicit request, accepted language and default, with validated supported locales. Check middleware order (auth/session/API), config caching and queued jobs. In persistent workers (Octane/Horizon/queue) restore locale after each task/request; no global Carbon state leaks. Prefer per-instance locale formatting; the `Carbon::setLocale` sample in locale-formatting.md is not a blanket instruction.
- For notification/mail locale use supported per-recipient APIs/locale preference, and test queued rendering. Include job retry, recipient locale change policy, scheduled alerts, admin recipients and guest users. Avoid live mail/SMS/push calls during testing.
- Test via existing feature/unit tests against isolated DB and fake integrations; validate all locale combinations and error response codes/schema. Use `php -l` for edited PHP syntax (no execution), trusted test commands only after inspecting environment. Do not execute arbitrary locale PHP files to export data; parse statically or use trusted application tooling in isolation. Do not run optimize:clear/cache:clear against production/shared caches. Do not run migrations, seeders or destructive commands without scope/approval.
