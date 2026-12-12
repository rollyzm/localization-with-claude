# Translation defect taxonomy

Classify problematic translations into these 13 categories. Each locale pack lists the same numbers
with language-specific examples (`../locales/<code>/`); example:
[Turkish defects](../locales/tr/defects.md). The examples below use the English source only; the
target side is described, not written in any language.

### 1. Literal / machine translation
Word-by-word rendering of source structure or idioms; understandable but not how the target language
says it. Example: "Something went wrong." rendered word-for-word instead of the language's standard
short error phrase. Prefer the natural, established phrasing.

### 2. Wrong context
A word with several meanings translated in the wrong sense. High-risk source words: Order, Post,
Plan, Check, Apply, Charge, Balance, Driver, Request. Example: "Order" in a shop translated as
"sequence". Always inspect the screen, feature, key name, surrounding strings or source usage before
deciding.

### 3. Inconsistent terminology
One concept with several translations across the product. Example: "Subscription" rendered three
ways on three screens; "Delete" and "Remove" mixed for the same action. Determine the correct term in
product context, standardize it, and keep a terminology map ([terminology.md](terminology.md)).

### 4. Wrong register / overly formal
Unnecessarily formal (or informal) address for the product's audience, or mixed registers. Example:
bureaucratic polite forms on every button of a consumer app. The locale pack states the usual
default; legal, governmental or intentionally formal products are exceptions.

### 5. Awkward phrasing
Grammatically correct and understandable but unnatural or verbose. Example: "It is required that you
log in to your account" instead of "Log in to continue". Rewrite naturally without changing meaning.

### 6. Wrong UI length
Text that overflows buttons, tabs, chips, menus or navigation bars. Example: a "Save changes" button
that wraps on a narrow screen where "Save" is enough. Prefer concise natural wording in visibly
constrained places; never shorten important legal or explanatory content merely to fit.

### 7. Capitalization
English Title Case copied into a language that uses sentence case, or casing applied without locale
rules. Example: a full sentence with every word capitalized. Follow the language's conventions (see
the pack) and the application's existing design convention consistently.

### 8. Punctuation and spacing
Double spaces, missing punctuation, wrong spacing before punctuation, repeated exclamation marks,
inconsistent ellipsis (`..`, `…`, `....`), incorrect apostrophes, quotation marks or other source
conventions copied into the target. Example: "Loading.." on one screen and "Loading..." on another.
Use one form unless the design system specifies otherwise.

### 9. Character and script quality
Target-language letters replaced by ASCII look-alikes, missing diacritics, wrong script, mojibake or
fonts without the needed glyphs. Example (Turkish): `Sifre` instead of `Şifre`. Fix user-facing text
only; do not modify identifiers, slugs, code keys or URLs because they omit diacritics.

### 10. Mixed language
Source-language UI left on a target-language screen. Example: a settings screen with translated
headings and an English "Save Changes" button. Review menus, empty states, validation errors,
dialogs, tooltips, snackbars, loading states, native permission descriptions, admin UI, emails and
push notifications. Intentional English (brands, technical terms) is documented, not a defect. See
[runtime-leaks.md](runtime-leaks.md) for leaks key coverage cannot see.

### 11. Placeholder quality
Correct wording but broken placeholders, or untranslated example values inside input placeholders.
Example: source `Hello :name, you have :count messages.` with the target renaming `:name` into the
target language. Placeholder names must remain identical ([message-contracts.md](message-contracts.md)).
Identifier-shaped example values (`check_order_status`, `order_id`, `https://api.example.com/orders`)
are examples for the user, not contracts: localize them within the field's validation rule (ASCII
transliteration for ASCII-only identifier fields) and keep protocol examples (`Authorization`,
`Bearer …`).

### 12. Grammar with dynamic values
Inflection, case, gender, article or agreement that changes with the interpolated value. Example:
`{name}'s profile` where the possessive form depends on the name. Do not hard-code a form that is
only right for some values; prefer structures that avoid it or use `select`/`plural` where the
framework supports it.

### 13. Product-specific terminology
Established product or domain vocabulary replaced by dictionary translations. Example: "Checkout" in
e-commerce translated as "exit" rather than "payment". Branded features (e.g. "Boost") may
intentionally stay untranslated. Use product context, not a fixed dictionary; domain glossaries live
in the locale pack.
