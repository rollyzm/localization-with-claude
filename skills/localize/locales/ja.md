# Japanese (`ja`) locale pack

> **Status:** unreviewed starter — native reviewers wanted.
> Native speakers: please correct anything below in a pull request.
> Everything below is guidance for an agent localizing UI text into this language. Where a rule is a
> style choice rather than a language fact, say so and defer to the project's own glossary or style guide.

Load this file only when the target locale is `ja` (or a regional variant listed below). The core
workflow, contracts and safety rules live in `../SKILL.md` and `../references/`; this pack adds
only what is specific to the language.

## 1. Locale codes and fallback
- One catalogue, `ja`; `ja-JP` is the only regional tag in common use. Fallback: `ja-JP` → `ja` → source language.
- Always set `lang="ja"` on the document or localized region. Chinese and Japanese share code points (Han unification);
  without `lang="ja"` browsers may draw kanji with Chinese glyph shapes.

## 2. Register and voice
- **Convention:** sentences in UI use the polite です/ます form: `ファイルを保存しました。`
- **Convention:** buttons and menu items use short nouns, usually kanji compounds: `保存`, `削除`, `送信`.
  `保存する` style is used by some products; follow the project.
- Do not translate "you" as `あなた`; it sounds direct or distant. Omit the subject, which Japanese allows.
```
Bad:  あなたのプロフィールを更新しました。
Good: プロフィールを更新しました。
```
- Requests use `〜してください`; customer-facing text may use humble/respectful forms (`ご確認ください`,
  `お待ちください`). Choose the honorific level once per product (**style choice**) and avoid double honorifics.
- Errors: state what failed and what to do; no blame, no exclamation marks:
  `ファイルを保存できませんでした。もう一度お試しください。`

## 3. Grammar traps in UI strings
**Word order.** Japanese is verb-final; English fragments in English order cannot be concatenated.
```
Bad:  "削除 " + item + "?"
Good: {item}を削除しますか？
```
**Particles stay outside the placeholder.** Nouns do not inflect, so `{name}`, `{item}` are safe, but the particle
(`を`, `が`, `に`, `の`) must be in the message, directly after the placeholder, with no space.
```
Bad:  {item} を 削除しました
Good: {item}を削除しました。
```
**Honorific suffix on names.** `{name}さん` is common in greetings (**convention**); do not add `さん` to company names,
group names or the user's own name in places like "Signed in as". Follow the project.

**Counters.** A number needs a counter suffix that depends on the thing counted (section 4).
```
Bad:  3 ファイルを削除しました
Good: 3件のファイルを削除しました。
```

## 4. Plurals and selects
CLDR cardinal categories for `ja` (checked with `Intl.PluralRules`): only `other`. Nouns have no plural form.
ICU messages still need the `plural` wrapper with an `other` branch; `=0` is useful for empty states.
```
{count, plural,
  =0    {ファイルは削除されませんでした}
  other {#件のファイルを削除しました}
}
```
Counters matter even though plural forms do not. Common ones in UI (pick per noun, follow the project glossary):

| Counter | Used for | Example |
|---|---|---|
| 件 | items, records, results, notifications | `#件の結果` |
| 個 | generic objects | `#個のファイル` (some products use 件) |
| 人 / 名 | people (`名` is more formal) | `#人のメンバー` |
| 枚 | flat things: images, sheets | `#枚の画像` |
| 回 | times, occurrences | `#回` |
| 通 | messages, emails, letters | `#通のメール` |

`select` is rarely needed for grammar (no gender, no case).

## 5. Capitalization and punctuation
- No letter case in kana or kanji. Latin words inside Japanese keep their normal case.
- Use full-width punctuation in Japanese text: `。` `、` `「」` (nested `『』`), `（）`, `？`, `！`.
  Many products avoid `！` in UI (**style choice**).
- **Convention:** buttons, headings, labels and menu items have no `。`; full sentences end with `。`.
- No spaces between words. Whether to put a half-width space between Japanese and Latin letters or digits
  (`3 件` vs `3件`) is a **style choice**; follow the project and be consistent.
- Use half-width for Latin letters and digits; never half-width katakana (`ｶﾀｶﾅ`) or full-width digits in UI (**convention**).
- Katakana loanwords: the trailing long vowel mark (`ユーザー` vs `ユーザ`, `サーバー` vs `サーバ`) is a
  **style choice**; many current style guides write `ー`. Use one form everywhere.
- Ellipsis: `…` (`読み込み中…`).

## 6. Length, layout and script
- Japanese usually needs fewer characters than English but each glyph is full-width, so rendered width can be
  similar. Do not assume strings get shorter; test.
- Lines break between almost any two characters. Line-start/line-end prohibitions (kinsoku) keep `。、」）ー` and small
  kana off the start of a line. Browsers apply them; `line-break: strict` makes them stricter.
- Do not use `word-break: break-all` on Japanese text, and avoid `word-break: keep-all` unless every string fits (it
  forbids breaks between kanji/kana and can overflow). Newer browsers offer `word-break: auto-phrase` for phrase-based
  breaking in Japanese; check support before relying on it. Use `overflow-wrap: anywhere` for long URLs.
- Fonts: Japanese fonts are large; prefer a system font stack with Japanese faces, or subset web fonts.
  Italic is not part of Japanese typography; use weight or `「」` for emphasis (**convention**).
- Vertical text (`writing-mode: vertical-rl`) is not used in normal app UI.
- IME input: Enter confirms kana-kanji conversion. Do not submit forms or send messages on Enter while
  `event.isComposing` is true (or between `compositionstart` and `compositionend`).
- Truncate by grapheme (`Intl.Segmenter`) or with CSS `text-overflow`; never `slice()` by code unit (it can split surrogate pairs and combining marks).
- Names: when a product sorts or searches people, it usually needs a separate reading (furigana) field.

## 7. Dates, numbers and currency
Real output from Node 26 (ICU 78.3, CLDR 48).
```
new Intl.NumberFormat('ja-JP').format(1234567.5)                         "1,234,567.5"
new Intl.NumberFormat('ja-JP', {style:'currency', currency:'JPY'}).format(1234.5)  "￥1,235"   (U+FFE5, 0 decimals, rounded)
new Intl.NumberFormat('en-US', {style:'currency', currency:'JPY'}).format(1234)    "¥1,234"   (U+00A5)
new Intl.NumberFormat('ja-JP', {notation:'compact'}).format(12345678)    "1235万"
new Intl.NumberFormat('ja-JP', {style:'percent'}).format(0.25)           "25%"
new Intl.DateTimeFormat('ja-JP', {dateStyle:'short'}).format(new Date(2026,11,12))   "2026/12/12"
new Intl.DateTimeFormat('ja-JP', {dateStyle:'medium'}).format(new Date(2026,11,12))  "2026/12/12"
new Intl.DateTimeFormat('ja-JP', {dateStyle:'long'}).format(new Date(2026,11,12))    "2026年12月12日"
new Intl.DateTimeFormat('ja-JP', {dateStyle:'full'}).format(new Date(2026,11,12))    "2026年12月12日土曜日"
new Intl.DateTimeFormat('ja-JP', {timeStyle:'short'}).format(new Date(2026,11,12,14,5)) "14:05"
new Intl.DateTimeFormat('ja-JP', {hour:'numeric', minute:'2-digit', hour12:true}).format(new Date(2026,11,12,14,5)) "午後2:05"
new Intl.DateTimeFormat('ja-JP-u-ca-japanese', {dateStyle:'long'}).format(new Date(2026,11,12))  "令和8年12月12日"
new Intl.ListFormat('ja', {type:'conjunction'}).format(['A','B','C'])   "A、B、C"
new Intl.RelativeTimeFormat('ja', {numeric:'auto'}).format(-1, 'day')   "昨日"
```
- `medium` and `short` give the same result in `ja-JP`; use `long` when the `年月日` form is wanted.
- Yen has no minor unit: `Intl` rounds `1234.5` to `￥1,235`. Store and send amounts as integers.
- The Japanese era calendar (`-u-ca-japanese`) is a product decision, usually for official or government forms.
- Large numbers group by 万 (10⁴) and 億 (10⁸) in compact notation; let `Intl` produce them.
- **Never hand-format** (`"¥" + amount`, `年月日` templates in catalogues). Use `Intl` or ICU `{d, date, long}`.

## 8. Casing, sorting and search
- Kana and kanji have no case. Full-width Latin does: `'ｆｉｌｅ'.toUpperCase()` is `'ＦＩＬＥ'`.
- Search folding (search keys only): NFKC turns full-width Latin/digits to half-width and half-width katakana to
  full-width (`'ＡＢＣ１２３'` → `'ABC123'`, `'ｶﾀｶﾅ'` → `'カタカナ'`). `Intl.Collator('ja', {sensitivity:'base'})`
  treats `かき` and `カキ` as equal.
- `Intl.Collator('ja')` sorts kana in syllabary order; kanji cannot be sorted by reading without stored readings.
- Words are not space-separated. For search indexing use `Intl.Segmenter('ja', {granularity:'word'})`
  (`設定を保存しました` → `設定 / を / 保存 / しま / した` on this runtime; dictionary-based, not perfect).

## 9. Terminology: common UI terms
| English | Preferred | Avoid | Note |
|---|---|---|---|
| Save | 保存 | セーブ | `セーブ` fits games. |
| Cancel | キャンセル | | `取り消し` means undo or revoke. |
| Delete | 削除 | | |
| Settings | 設定 | セッティング | |
| Sign in / Log in | ログイン | | `サインイン` also used; match the platform and pair with sign-out. |
| Sign up | 新規登録 | | `アカウント作成` is also common. |
| Sign out | ログアウト | | `サインアウト` if sign-in is `サインイン`. |
| Dashboard | ダッシュボード | | |
| Search | 検索 | サーチ | |
| Loading… | 読み込み中… | ローディング | |
| Something went wrong | 問題が発生しました | 何かがうまくいきませんでした | Literal translation sounds unnatural. |
| Edit | 編集 | | |
| Upload / Download | アップロード / ダウンロード | | |
| Share | 共有 | シェア | `シェア` is casual; fine in social features. |
| Copy / Paste | コピー / 貼り付け | ペースト | |
| Notifications | 通知 | | |
| Profile | プロフィール | | |
| Account | アカウント | | |
| Password | パスワード | | |
| Email address | メールアドレス | | |
| Retry | 再試行 | | `もう一度試す` is softer. |
| Next / Back | 次へ / 戻る | | |
| Submit | 送信 | | |

## 10. English that may stay
- Brand and product names stay in Latin script unless the brand has an official katakana form.
- Acronyms such as API, URL, USB, Wi-Fi stay in Latin script.
- `OK` is commonly kept as `OK` on Japanese buttons; follow the platform.
- Many technical terms are written as katakana loanwords rather than left in English (`サーバー`, `ブラウザー`);
  use the project glossary.
- Must be translated: `aria-label`, `alt`, input placeholders, page titles, email subjects, notifications,
  validation messages.

## 11. Review checklist
- [ ] `lang="ja"` is set so kanji render with Japanese glyphs.
- [ ] Sentences use です/ます; buttons are short nouns without `。`; no `あなた`.
- [ ] Full-width `。、「」` in Japanese text; no half-width katakana; no stray spaces between words.
- [ ] Particles sit directly after placeholders; no English word order.
- [ ] Every count has a suitable counter; ICU messages still use `plural` with `other`.
- [ ] Long-vowel mark and Latin spacing follow one consistent project choice.
- [ ] Enter during IME composition does not submit.
- [ ] No hand-formatted numbers, dates or yen amounts.
- [ ] Terms match the project glossary; sign-in and sign-out wording are paired.

## 12. Sources
- Unicode CLDR: https://cldr.unicode.org/ (plural rules: https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html)
- W3C Internationalization: https://www.w3.org/International/
- W3C, Requirements for Japanese Text Layout (JLReq): https://www.w3.org/TR/jlreq/
- CSS Text Module Level 3: https://www.w3.org/TR/css-text-3/ — MDN `line-break`: https://developer.mozilla.org/en-US/docs/Web/CSS/line-break
  and `word-break`: https://developer.mozilla.org/en-US/docs/Web/CSS/word-break
- ICU MessageFormat: https://unicode-org.github.io/icu/userguide/format_parse/messages/
- Microsoft localization style guides (Japanese): https://learn.microsoft.com/en-us/globalization/reference/microsoft-style-guides
- Android localization guide: https://developer.android.com/guide/topics/resources/localization
- JIS X 4051 (Japanese text composition rules) — name only.
