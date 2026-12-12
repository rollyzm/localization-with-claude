# Translation keys and message safety

The main SKILL.md safety and scope rules take precedence. Target-language versions of these examples
are in the locale pack; example: [Turkish](../locales/tr/examples.md).

# Translation key safety

Never change a key solely because it is English. Translate the value, keep the key.

Correct:

```json
{
  "login": "<target text for Log in>",
  "forgot_password": "<target text for Forgot password>"
}
```

Incorrect (key renamed into the target language):

```json
{
  "<login in target language>": "<target text for Log in>"
}
```

Existing application code may depend on keys. Preserve keys across all languages.

---

# Placeholders

Preserve placeholders exactly; translate only the text around them.

```text
Hello, :name     -> <greeting>, :name
Welcome, {name}  -> <welcome>, {name}
%d items         -> %d <items>
```

Other forms to preserve verbatim:

```text
{{ name }}
${name}
$name
%1$s
```

Never translate placeholder names. Before saving translated files, compare placeholder sets between
source and target.

Source:

```text
Your order #:order_id is ready.
```

Correct: the target sentence still contains `#:order_id`, in whatever position the grammar needs.

Incorrect: the target renames it, e.g. `#:siparis_no` (Example (Turkish)).

---

# Placeholder verification

Compare placeholders source vs target.

Examples to verify:

```text
:name
:count
{user}
{count}
%s
%d
%1$s
{{ name }}
${name}
```

Every placeholder present in the source must exist in the target unless the rendering system explicitly allows otherwise.

---

# JSON / syntax verification

For translated files validate syntax.

Check:

```text
JSON
ARB
YAML
PHP arrays
Dart
Blade
HTML
```

Do not accept a translation file that breaks parsing.

---

## ICU, plurals and format contracts
- Detect format per resource, not by assuming all braces are ICU: Flutter ARB/ICU, PHP :attribute, printf positional/non-positional, JS i18next interpolation, Vue messages, Android printf, iOS stringsdict, gettext, HTML/Markdown. Preserve type, positional order when non-positional, named argument identities, required multiplicity when meaningful, escaping and markup/link destinations. Compare rich-text tag balance/attributes with framework parser; never translate code blocks, URLs or interpolation expressions.
- In ICU validate balanced nesting, apostrophe escaping, `plural`, `select`, `selectordinal`, exact-value selectors, offset, `#` scope and mandatory `other` where supported. Use framework compiler; the helper script only detects common argument tokens and metadata, not full ICU grammar. Preserve selector values that represent app states/gender codes; adapt language-specific plural categories to target locale; exact numeric branches and business thresholds must remain equivalent. Do not copy English suffixes or plural forms mechanically.
- Example Flutter ARB source (confirm supported syntax in installed version): `"messageCount": "{count, plural, =0{No messages} one{{count} message} other{{count} messages}}"`. The target keeps `count`, the `=0` business branch and `other`, and uses the target's CLDR categories (the locale pack lists them). Preserve `count` metadata and type. Test 0, 1, 2, 5, 11, 100, fractional if accepted, invalid/missing arguments, longest names, HTML escaping and nested selectors.
- Laravel `trans_choice` interval example: `'{0} No messages|{1} :count message|[2,*] :count messages'` (source), for nonnegative integer counts only. The target may merge or split ranges only where its plural rules need it (one form for all counts ≥ 1, or extra forms); the `{0}` branch and every business threshold keep their meaning. If negatives/fractions are valid, specify and test their behavior. Do not change existing range semantics silently.
- A source message and target can have different placeholder occurrence counts due to plural branches; compare argument identity and types first, then branch-level behavior. Reordered unnumbered printf placeholders require explicit compatibility review. Preserve percent escapes, literal braces and ICU apostrophes. Do not convert `:NAME` / `:Name` capitalization semantics accidentally.
- Resource completeness: parse strictly (duplicate keys before parser overwrites; null/non-string where strings expected; shape mismatch, source/target-only keys, obsolete metadata). Extra keys may be legitimate locale-specific entries. Detect same-value candidates but exclude intentional brands/technical tokens. Check dynamic keys and namespaces before removing anything. Avoid rendering raw keys or silently falling back to the source locale. Keep stable resource key naming for new strings and existing key names unchanged.
