# API and integration safety

The main SKILL.md safety and scope rules take precedence. Target-language example: [Turkish](../locales/tr/examples.md).

# API errors

Translate user-facing error messages only.

Example:

```json
{
  "success": false,
  "message": "<translated: Incorrect email or password.>"
}
```

Preserve:

```text
HTTP status
error code
JSON keys
machine-readable identifiers
```

Prefer stable error codes for application logic.

Example:

```json
{
  "code": "INVALID_CREDENTIALS",
  "message": "<translated: Incorrect email or password.>"
}
```

Do not translate:

```text
INVALID_CREDENTIALS
```

---

## Compatibility and external dependencies
- Locate clients (including older released mobile apps), tests, gateways, webhooks, job consumers and analytics that compare message text (`==`, `contains`, switch, regex). If text is functional, preserve contract; map stable codes to localized display in client or propose separately approved migration. Do not add/change API fields unilaterally. Contract tests cover status, schema, types, codes, canonical dates/numbers and success/error cases across locales and versions.
- Audit framework exceptions, validation, auth throttling, authorization, payment declines, transport errors, WebSocket/SSE/real-time payloads, remote config and external SDKs. Never return raw stack traces, tokens, payment details or vendor error internals as user text. Map known stable error codes; unknown errors get truthful generic fallback. Preserve diagnostics in existing secure logs.
- Maps/geo: map SDK language/region, geocoding, directions, place labels, attribution, units and mixed-language place names. Do not translate real addresses or coordinates, alter routing or hide attribution. Vendor-provided localized results may not be controllable.
- Payments: provider locale, hosted checkout/3DS, redirect/callbacks, refund/commission/balance, invoice text and unsupported languages. Never change signed payloads, HMAC, amounts, currency or status. Test sandbox or mocks only; document external pages not under application control.
- Third-party SDKs: inspect actual supported locale API (Firebase Auth, payment, maps, analytics consent, social sign-in, customer support, calendar, captcha); configure only if supported. Audit remote HTML/WebView and deep links. Respect provider terms and preserve app IDs. Record vendor-controlled copy as REVIEW REQUIRED if untestable.
