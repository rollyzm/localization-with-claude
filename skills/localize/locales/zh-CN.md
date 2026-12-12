# Simplified Chinese (`zh-CN`) locale pack

> **Status:** unreviewed starter — native reviewers wanted.
> Native speakers: please correct anything below in a pull request.
> Everything below is guidance for an agent localizing UI text into this language. Where a rule is a
> style choice rather than a language fact, say so and defer to the project's own glossary or style guide.

Load this file only when the target locale is `zh-CN` (or a regional variant listed below). The core
workflow, contracts and safety rules live in `../SKILL.md` and `../references/`; this pack adds
only what is specific to the language.

## 1. Locale codes and fallback
- `zh-CN` (Mainland China) and `zh-Hans` (Simplified script) usually map to the same catalogue; `zh-SG` also uses
  Simplified characters. Platforms name it differently (`zh-Hans`, `zh-CN`, `values-zh-rCN`); map all of them.
- `zh-TW` and `zh-HK` (`zh-Hant`, Traditional) are **separate locales** with their own catalogues. They differ in
  vocabulary, not just characters: 软件/軟體, 文件/檔案, 信息/資訊, 视频/影片, 网络/網路, 默认/預設.
- Never produce Traditional text by converting Simplified characters mechanically, and never mix the two scripts
  in one catalogue. Do not let `zh-TW`/`zh-HK` fall back to `zh-CN` without product sign-off.
- Fallback for this pack: `zh-Hans-CN`, `zh-Hans`, `zh-SG` → `zh-CN` → source language.

## 2. Register and voice
- **Convention:** `您` (polite) is common in enterprise, finance and support text; `你` in many consumer apps.
  Follow the project's choice and never mix them. Often the pronoun can be omitted entirely.
```
Bad:  您的个人资料已更新。你可以继续。
Good: 个人资料已更新。
```
- **Convention:** buttons and menu items are short verbs or verb-object phrases, usually two to four characters:
  `保存`, `取消`, `删除`, `添加成员`.
- Requests use `请`: `请输入密码。` Errors are direct and neutral: `无法保存文件。请重试。` or `保存失败`.
- Avoid the passive `被` for neutral events; it can read as negative (**convention**): `文件已删除`, not `文件被删除了`.

## 3. Grammar traps in UI strings
Chinese words do not inflect, so placeholders are safe in form, but order and particles still break.

**Word order.** Modifiers come before the noun; time and place before the verb. Do not concatenate in English order.
```
Bad:  "删除 " + item + "?"
Good: 要删除{item}吗？
```
**Measure words.** A number needs a classifier before the noun (section 4).
```
Bad:  已选择 {count} 文件
Good: 已选择 {count} 个文件
```
**No `们` with numbers.** `们` never follows a counted noun.
```
Bad:  3 个用户们
Good: 3 个用户
```
**Possessive.** `{name}的文件` is fine; drop "your" when context makes it clear: "Your files" → `文件` or `我的文件`
in navigation (**convention** for "My …" menus).

**Ambiguous source words.** "File" is `文件`, "document" is `文档`; "account" is `账户` or `账号` (**style choice**; pick one).

## 4. Plurals and selects
CLDR cardinal categories for `zh` (checked with `Intl.PluralRules`): only `other`. Nouns have no plural form.
ICU messages still need the `plural` wrapper with an `other` branch; `=0` is useful for empty states.
```
{count, plural,
  =0    {未选择文件}
  other {已选择 # 个文件}
}
```
Measure words matter even though plural forms do not (follow the project glossary):

| Measure word | Used for | Example |
|---|---|---|
| 个 | generic items, files, users | `# 个文件` |
| 条 | messages, records, comments, rules | `# 条消息` |
| 项 | items in a list, settings, tasks | `# 项设置` |
| 张 | images, cards, tables | `# 张图片` |
| 位 | people (polite) | `# 位成员` |
| 封 | emails, letters | `# 封邮件` |
| 次 | times, attempts | `# 次` |

`select` is rarely needed for grammar (no grammatical gender; `他`/`她` differ only in writing).

## 5. Capitalization and punctuation
- No letter case in Chinese characters; Latin words inside Chinese keep their normal case.
- Use full-width punctuation in Chinese text: `，` `。` `：` `；` `？` `！` `（）`.
- Quotation marks in Mainland usage: `“…”`, nested `‘…’`. `「…」` is the Taiwan/Hong Kong convention; do not use it in `zh-CN`.
- Enumeration comma `、` between list items; `Intl.ListFormat('zh-CN')` gives `A、B和C`.
- Title marks `《》` for titles of works. Ellipsis in running text is `……` (two `…` characters); a single `…` on short progress labels such as `正在加载…` is a **style choice**.
- **Convention:** no `。` at the end of buttons, headings, labels and menu items; full sentences end with `。`.
- No spaces between Chinese characters. A half-width space between Chinese and Latin letters or digits
  (`3 个文件` vs `3个文件`) is a **style choice**; follow the project and be consistent.
- Use half-width digits and Latin letters; full-width digits (`１２３`) are not used in UI (**convention**).

## 6. Length, layout and script
- Chinese usually needs fewer characters than English but each glyph is full-width; rendered width is often
  shorter, not always. Very short labels can look cramped next to icons; test.
- Lines break between almost any two characters. Punctuation like `，。、）` must not start a line; browsers handle
  this, and `line-break: strict` makes it stricter. Do not use `word-break: keep-all` on Chinese (it can overflow).
  Use `overflow-wrap: anywhere` for long URLs.
- Set `lang="zh-CN"` (or `zh-Hans`). Han unification means the same code point is drawn with Mainland, Taiwan or
  Japanese glyph shapes depending on `lang` and the font stack.
- Fonts: Chinese fonts are large; prefer a system font stack with Simplified Chinese faces first, or subset web fonts.
  Italic is not used for Chinese emphasis; use weight (**convention**).
- IME input: Enter confirms pinyin conversion. Do not submit forms or send messages while `event.isComposing` is true.
- Truncate by grapheme (`Intl.Segmenter`) or with CSS `text-overflow`; never `slice()` by code unit (rare characters
  outside the BMP are surrogate pairs).
- Length limits: decide whether `maxLength` counts characters or bytes; a CJK character is 3 bytes in UTF-8.

## 7. Dates, numbers and currency
Real output from Node 26 (ICU 78.3, CLDR 48).
```
new Intl.NumberFormat('zh-CN').format(1234567.5)                          "1,234,567.5"
new Intl.NumberFormat('zh-CN', {style:'currency', currency:'CNY'}).format(1234.5)  "¥1,234.50"   (U+00A5)
new Intl.NumberFormat('zh-CN', {notation:'compact'}).format(12345678)     "1235万"
new Intl.DateTimeFormat('zh-CN', {dateStyle:'short'}).format(new Date(2026,11,12))   "2026/12/12"
new Intl.DateTimeFormat('zh-CN', {dateStyle:'medium'}).format(new Date(2026,11,12))  "2026年12月12日"
new Intl.DateTimeFormat('zh-CN', {dateStyle:'full'}).format(new Date(2026,11,12))    "2026年12月12日星期六"
new Intl.DateTimeFormat('zh-CN', {timeStyle:'short'}).format(new Date(2026,11,12,14,5)) "14:05"
new Intl.DateTimeFormat('zh-CN', {hour:'numeric', minute:'2-digit', hour12:true}).format(new Date(2026,11,12,14,5)) "下午2:05"
new Intl.ListFormat('zh-CN', {type:'conjunction'}).format(['A','B','C'])  "A、B和C"
new Intl.RelativeTimeFormat('zh-CN', {numeric:'auto'}).format(-1, 'day')  "昨天"
new Intl.NumberFormat('zh-TW', {style:'currency', currency:'TWD'}).format(1234.5)  "$1,234.50"
```
- The currency must come from data, not from the locale: `zh-CN` text can show USD prices, and `zh-TW` shows `$`
  for TWD. Always pass `currency` explicitly.
- Large numbers group by 万 (10⁴) and 亿 (10⁸) in compact notation; let `Intl` produce them.
- **Never hand-format** (`"¥" + amount`, `年月日` templates in catalogues). Use `Intl` or ICU `{d, date, medium}`.

## 8. Casing, sorting and search
- No case. Fold full-width Latin and digits for search keys with NFKC (`'ＡＢＣ１２３'` → `'ABC123'`).
- `Intl.Collator('zh-CN')` sorts by pinyin by default (`帮助, 设置, 图片, 文件, 账户` on this runtime); `zh-CN-u-co-stroke`
  sorts by stroke count (`文件, 设置, 图片, 账户, 帮助`). Which order a list uses is a product decision.
- Words are not space-separated. For search indexing use `Intl.Segmenter('zh', {granularity:'word'})`
  (`保存设置失败` → `保存 / 设置 / 失败` on this runtime).
- Pinyin or initial-letter search is a product feature that needs a library; do not hand-roll it in a translation task.

## 9. Terminology: common UI terms
The Avoid column lists Traditional characters or Taiwan/Hong Kong vocabulary that must not appear in `zh-CN`.

| English | Preferred | Avoid | Note |
|---|---|---|---|
| Save | 保存 | 儲存 | |
| Cancel | 取消 | | |
| Delete | 删除 | 刪除 | |
| Settings | 设置 | 設定 | |
| Sign in / Log in | 登录 | 登入 | |
| Sign up | 注册 | 註冊 | |
| Sign out | 退出登录 | 登出 | `退出` alone can mean "exit the app". |
| Dashboard | 仪表板 | | `仪表盘`, `控制台` also used; follow the glossary. |
| Search | 搜索 | 搜尋 | |
| Loading… | 正在加载… | 載入中 | `加载中…` also common. |
| Something went wrong | 出错了 | | `发生错误` is more formal. |
| Edit | 编辑 | 編輯 | |
| Upload / Download | 上传 / 下载 | 上傳 / 下載 | |
| Share | 分享 | | `共享` for shared access to resources (folders, permissions). |
| Copy / Paste | 复制 / 粘贴 | 貼上 | |
| Notifications | 通知 | | |
| Profile | 个人资料 | | |
| Account | 账户 | 帳戶 | `账号` also common (style choice). |
| Password | 密码 | 密碼 | |
| Email | 电子邮件 | 電子郵件 | `邮箱` for the address field is common. |
| Default | 默认 | 預設 | |
| Software | 软件 | 軟體 | |
| Video | 视频 | 影片 | |
| Retry | 重试 | | |
| Next / Back | 下一步 / 返回 | | |
| Submit | 提交 | | |

## 10. English that may stay
- Brand and product names stay in Latin script unless the brand has an official Chinese name.
- Acronyms such as API, URL, USB, Wi-Fi, ID stay in Latin script; `App` is common in casual UI, `应用` in formal text.
- Must be translated: `OK` (`确定`), units in sentences, `aria-label`, `alt`, input placeholders, page titles,
  email subjects, notifications, validation messages.

## 11. Review checklist
- [ ] Only Simplified characters and Mainland vocabulary; no Traditional forms from the Avoid column.
- [ ] One choice of `您` or `你` throughout; pronouns omitted where natural.
- [ ] Full-width `，。：？！（）` and `“”` in Chinese text; no `「」`; no stray spaces between characters.
- [ ] Latin/digit spacing follows one consistent project choice.
- [ ] Every count has a suitable measure word; ICU messages still use `plural` with `other`; no `们` after numbers.
- [ ] No English word order from concatenation.
- [ ] `lang="zh-CN"` is set; Enter during IME composition does not submit.
- [ ] No hand-formatted numbers, dates or currency; currency code passed explicitly.
- [ ] Terms match the project glossary.

## 12. Sources
- Unicode CLDR: https://cldr.unicode.org/ (plural rules: https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html)
- W3C Internationalization: https://www.w3.org/International/
- W3C, Requirements for Chinese Text Layout (clreq): https://www.w3.org/TR/clreq/
- CSS Text Module Level 3: https://www.w3.org/TR/css-text-3/
- ICU MessageFormat: https://unicode-org.github.io/icu/userguide/format_parse/messages/
- Microsoft localization style guides (Chinese Simplified): https://learn.microsoft.com/en-us/globalization/reference/microsoft-style-guides
- Android localization guide: https://developer.android.com/guide/topics/resources/localization
- GB/T 15834, General rules for punctuation (national standard of the People's Republic of China) — name only.
