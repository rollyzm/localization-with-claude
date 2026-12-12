# Translation quality and existing-translation review

The main SKILL.md safety and scope rules take precedence. Language-specific standards, preferred
wording and examples are in the target locale pack (`../locales/<code>.md`); example:
[Turkish](../locales/tr/language-quality.md).

## Existing translation quality audit

If target-locale translations already exist, **do not assume they are correct**. Before adding or
replacing translations, evaluate the current localization.

Review:

- naturalness
- context accuracy
- terminology consistency
- grammar
- spelling
- punctuation
- capitalization
- placeholder integrity
- UI length
- tone consistency
- remaining English (source-language) text
- literal/machine-translated phrasing
- mistranslated technical/product terminology
- inconsistent button labels
- missing or replaced target-script characters (e.g. ASCII transliteration)
- mixed formal/informal address

The objective is not translation completeness. The objective is **native-quality UX in the target
language**.

Classify defects with [defect-taxonomy.md](defect-taxonomy.md); the locale pack gives
language-specific examples.

## Translation quality scoring

When a target locale is present, evaluate it internally across:

```text
Completeness
Naturalness
Context accuracy
Consistency
Grammar
Placeholder safety
UI suitability
```

Do not merely count translated keys. A localization can be 100% complete and still be poor quality.
Do not report an arbitrary numeric score; report findings with evidence.

## Existing translation review workflow

When the target locale already exists:

1. Read the source language and the target translation together.
2. Inspect how the key is used in the UI when context is unclear.
3. Identify literal/machine translations.
4. Identify context errors.
5. Build a terminology consistency map ([terminology.md](terminology.md)).
6. Check placeholders ([message-contracts.md](message-contracts.md)).
7. Check target-script characters and encoding ([unicode-search.md](unicode-search.md)).
8. Check button/tab length.
9. Check formal vs informal tone against the pack's register rule and the project's existing choice.
10. Rewrite only strings that genuinely improve.
11. Preserve good existing translations.
12. Run another English-remnant and consistency sweep.

Do not rewrite every string merely to create changes.

## Regression rule

Do not replace a good human translation with a worse literal translation. When source and target
differ structurally but the target text is natural and semantically correct, keep it. Translation
fidelity means preserving **meaning**, not English word order.

## Context-aware translation

Do not translate words without context. Many source words map to different target words by meaning:

```text
Order  -> purchase order | position in a queue | sort order
Post   -> social post | publish (verb) | HTTP POST (unchanged)
Plan   -> subscription package | plan | subscription
Check, Apply, Charge, Balance, Driver, Request: same problem
```

Decide from the screen, feature, key name, surrounding strings or source usage. Example (Turkish):
`Order` is `Sipariş` in a shop but `Sıralama` in a sort menu; see
[examples](../locales/tr/language-quality.md#context-aware-translation-turkish-candidates).

## Tone principles

Default application tone, unless the project or locale pack says otherwise:

- clear
- concise
- professional
- natural
- friendly without being informal

Buttons should generally be short. Confirmation dialogs ask a direct question and offer a short,
specific action pair (cancel + the destructive verb), not generic `Yes`/`No`. Avoid unnecessarily
long button labels. Avoid bureaucratic or over-formal phrasing unless the product is legal,
governmental or intentionally formal. Keep one register (formal or informal address) across the
product; the locale pack states the usual default for that language.

## Language-neutral checks
- Count phrases: follow the target language's plural rules and agreement (see the pack's plural
  section); preserve exact quantity and units; zero, negative and fractional counts must keep their
  meaning.
- Avoid gendered or honorific assumptions about the user. Never derive a grammatical form (case,
  gender, suffix, article) by guessing from a name, acronym, number or foreign word; prefer neutral
  sentence structures. Do not concatenate translated fragments to form sentences.
- Label nouns and action verbs distinctly where the language distinguishes them. Follow the pack's
  capitalization rules and the product's design convention; check locale-aware uppercasing in
  uppercase buttons. Preserve domain/legal nuance and negation.
- Translate errors to actionable, accurate guidance without leaking security-sensitive distinctions.
  For auth, use a generic message appropriate to the actual authentication method; do not expose
  whether an account exists. Never imply completion if an operation is pending. Preserve severity,
  warnings, fees, consent and destructive action scope.
- Check truncation at the smallest supported width, expanded text size, multiline, keyboard and
  landscape. Do not solve by reducing accessibility or dropping important content. Use typography
  with every glyph the target language needs.
- Review spelling and terms against the project glossary and the language authority listed in the
  pack's sources. Do not automatically treat shared words (Video, Online, PDF, SMS, API) or brands as
  English leakage. Mark intentional exceptions with justification.
