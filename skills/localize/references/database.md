# Database and CMS localization safety

The main SKILL.md safety and scope rules take precedence. Target-language versions of these examples are in the locale pack; example: [Turkish](../locales/tr/examples.md).

# Database content audit

Before touching database-backed text, classify tables.

Possible user-facing system content:

```text
categories
settings
pages
faqs
onboarding
subscription_plans
notification_templates
email_templates
cms_pages
cities
countries
payment_methods
```

Possible user-generated content:

```text
users
messages
comments
reviews
posts
orders notes
support tickets
```

Never automatically translate user-generated text.

---

# Database translation strategy

Prefer one of these approaches.

## A. Existing Translation Columns

Example:

```text
name_en
name_<target>
description_en
description_<target>
```

Populate the target-language columns.

Do not overwrite English.

---

## B. JSON Translation Fields

Example:

```json
{
  "en": "Food",
  "<target>": "<target text>"
}
```

Add the target locale while preserving existing languages.

---

## C. Translation Table

Example:

```text
categories
category_translations
```

Insert target-locale rows.

---

## D. Single-Language Application

Only overwrite existing system content if:

- application is intentionally target-language-only
- data is not user-generated
- source data is safely backed up
- user requested replacement

Prefer creating a migration/seeder/update script instead of manually modifying production rows.

---

# SQL safety

Before bulk database localization:

- inspect schema
- inspect unique constraints
- inspect foreign keys
- inspect slug dependencies
- inspect indexes
- inspect enum logic

Do not translate:

```text
id
slug
code
type
status
role
permission
currency code
country code
API identifiers
```

unless application behavior explicitly expects translated values.

Example:

Keep:

```text
status = "pending"
```

Display the translated label (e.g. the target word for "Pending") from a label map.

Do not change the database status to a translated value such as:

```text
status = "<pending in target language>"
```

unless the application is explicitly designed that way.

---

# Slugs

Treat slugs separately from labels.

Example:

```text
Name: Electronics
Slug: electronics
```

Target display:

```text
<Name>: <Electronics in target language>
```

A translated slug is possible (the target word, reduced to the slug's allowed characters).

But only change slugs if requested.

Changing slugs can break:

- SEO URLs
- inbound links
- API routes
- app deep links
- cached URLs

Default behavior:

**translate labels, preserve existing slugs.**

---

# MySQL / MariaDB

Inspect charset/collation.

Prefer modern Unicode configuration such as:

```text
utf8mb4
```

Do not blindly change production collation.

Check whether the application already uses:

```text
utf8mb4_unicode_ci
utf8mb4_0900_ai_ci
```

or another compatible collation.

If charset is insufficient, provide a safe migration recommendation rather than applying destructive schema changes without review.

---

# Database deliverable

If database content requires localization, prefer generating one of:

```text
Laravel seeder
Laravel migration
SQL update script
JSON import
CSV translation mapping
```

The script should be idempotent where practical.

Use stable IDs or keys instead of brittle row-order assumptions.

Example:

```php
Category::where('slug', 'food')
    ->update(['name' => '<target text>']);
```

Safer than:

```php
Category::find(3)
```

unless IDs are guaranteed.

---

## Production-safe data workflow
1. Read schema/configuration and sample only minimal non-sensitive system data using authorized read-only access; classify by field and owner, not table name alone. Check tenant boundaries, soft deletes, revision history, JSON schema, locale relations, triggers, enum/check constraints, unique indexes and external consumers.
2. Prefer app-level label dictionaries for machine values; use existing locale columns/JSON/translation relations for system texts. Preserve other locales and canonical names. CMS editorial content requires owner review; never automatically translate user-generated text, personal names, actual addresses, identifiers or historical records.
3. Prepare explicit stable-key mapping with tenant ID when applicable, expected prior value/version (optimistic check), target field/locale, expected row count and skip conditions. Detect duplicate/missing keys, concurrent edits, uniqueness/collation conflicts and overwritten human translations. No broad UPDATE, no row-order matching, no unsafe dynamic SQL. Use bound parameters and allowlisted fields.
4. Provide read-only dry-run, before/after counts, transaction/batch plan, rollback mapping, backup/restore verification and review gate. Verify idempotency and rollback on a disposable fixture DB. For nontransactional DDL or external triggers use separate DBA-approved migration plan. Do not run production migration or alter collation/schema as part of translation without explicit approval.
5. Preserve search indexes, slugs and redirects unless separate SEO migration approved; preserve audit logs/history and references. Test application reads in each locale, fallback, filters, export and cache invalidation; do not rewrite canonical data to fix a display issue.
- For seed/demo data check reproducibility and fixture intent. A seeder must not overwrite existing tenant/system edits on re-run. A new migration must not assume production IDs or translate user records.
- DB report: table/field, owner/classification, stable key, expected/actual counts, changed vs skipped, conflict count, rollback status, environment, reviewer. Keep sensitive values out of reports. See assets/db-mapping.csv.
