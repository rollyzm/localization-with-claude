# Email and push notification localization

The main SKILL.md safety and scope rules take precedence. Target-language examples: [Turkish](../locales/tr/examples.md).

# Email localization

Inspect:

```text
resources/views/emails/
Mailables
Notifications
Markdown mail templates
```

Translate:

- subject
- greeting
- body
- CTA
- footer

Preserve:

- variables
- URLs
- tokens
- verification links
- reset links

Example: translate the `Reset Password` CTA label; do not change the actual reset URL.

---

# Push notifications

Translate user-visible notification strings.

Examples: `New message`, `Your order has been confirmed.` (title and body text).

Preserve payload keys:

```json
{
  "type": "order",
  "order_id": 123
}
```

Do not translate:

```text
type
order_id
```

---

## SMS, OTP, email and queued delivery
- Inventory templates in code, DB, provider console and remote configuration; check subject/preheader/plain text/HTML, footer, unsubscribe, action labels, fallback and expiry. Preserve URLs, tokens, OTP, placeholders, sender identity and consent. Test fake/local delivery only; no real messages or disclosure of recipients.
- SMS: check provider's actual GSM-7 basic/extension or national-language table support vs Unicode/UCS-2/UTF-16 accounting. Standard single/multipart limits often 160/153 GSM-7 septets and 70/67 UTF-16 code units, but provider behavior/headers differ. Extension characters may cost two septets; emoji/supplementary chars may use surrogate pairs. Render real template with fixture data before checking segmentation/cost; do not blindly strip target-language diacritics or silently change message content (Example (Turkish): [SMS encoding](../locales/tr/casing-search.md#sms)). Test long names, links, OTP expiry, segment count and delivery format using provider docs/sandbox. Never log actual OTP/token.
- Push: foreground/background/terminated states, Android notification channels, iOS localization key/args, data-only vs display payload, per-recipient locale, deep links, action labels, fallback and truncation. Existing OS channel names may need supported update strategy. Preserve FCM/APNs data keys and payload size limits. Test old clients and queued/scheduled jobs, avoid live delivery.
- AI/chat/TTS: distinguish user input from system output, configure desired output locale only within product policy, don't translate private user messages. Audit default/fallback prompts, tool error messages, streaming status, voice pronunciation of target-language names, date/time, amounts, abbreviations, digits and mixed languages. Use safe fixture data and sandbox/offline synthesis when available. Verify semantic accuracy; do not rewrite prompts in ways that change policy, tool contracts or safety behavior. Record provider limitations.
