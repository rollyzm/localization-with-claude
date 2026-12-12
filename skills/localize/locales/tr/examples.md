# Turkish translation and resource-file examples

Part of the Turkish pack: [tr.md](../tr.md). The rules these examples illustrate live in the core
references linked in each section; the core files show the same rules without Turkish text.

# Translation QA Examples

Source:

```text
Are you sure you want to remove this item?
```

Poor:

```text
Bu öğeyi kaldırmak istediğinizden emin misiniz?
```

Possible better UI translation:

```text
Bu öğeyi kaldırmak istiyor musunuz?
```

---

Source:

```text
Your account was successfully created.
```

Poor:

```text
Hesabınız başarılı bir şekilde oluşturuldu.
```

Prefer:

```text
Hesabınız başarıyla oluşturuldu.
```

---

Source:

```text
Invalid credentials.
```

Poor:

```text
Geçersiz kimlik bilgileri.
```

For a consumer email/password login screen, if consistent with existing auth policy and without exposing account existence, prefer:

```text
E-posta veya şifre hatalı.
```

Context matters.

---

Source:

```text
Manage subscription
```

Possible translations:

```text
Aboneliği Yönet
Paketi Yönet
Üyeliği Yönet
```

Choose according to how the product names the feature elsewhere.

---

# Translation Regression Rule

Do not replace a good human translation with a worse literal translation.

When source and target differ structurally but the Turkish text is natural and semantically correct, preserve the Turkish version.

Translation fidelity means preserving **meaning**, not English word order.

---

# Resource-file examples by stack

## Keys and placeholders ([message-contracts.md](../../references/message-contracts.md))

Keep the key, translate the value:

```json
{
  "login": "Giriş Yap",
  "forgot_password": "Şifremi Unuttum"
}
```

Incorrect (key renamed into Turkish):

```json
{
  "giris_yap": "Giriş Yap"
}
```

Placeholders stay identical:

```text
Hello, :name        -> Merhaba, :name
Welcome, {name}     -> Hoş geldiniz, {name}
%d items            -> %d öğe
```

```text
Your order #:order_id is ready.
Correct:   #:order_id numaralı siparişiniz hazır.
Incorrect: #:siparis_no numaralı siparişiniz hazır.
```

Turkish plural (CLDR `one`/`other`; a count is followed by a singular noun). Flutter ARB, confirm
syntax in the installed version:

```json
"messageCount": "{count, plural, =0{Mesaj yok} other{{count} mesaj}}"
```

Laravel `trans_choice` interval, nonnegative integer counts only:

```php
'{0} Mesaj yok|[1,*] :count mesaj'
```

## Flutter ([flutter.md](../../references/flutter.md))

`lib/l10n/app_en.arb` → create or update `lib/l10n/app_tr.arb`, preserving all keys and `@key` metadata:

```json
{
  "welcome": "Hoş geldiniz",
  "login": "Giriş Yap",
  "email": "E-posta",
  "password": "Şifre",
  "welcomeUser": "Hoş geldiniz, {name}",
  "@welcomeUser": {
    "placeholders": {
      "name": {
        "type": "String"
      }
    }
  }
}
```

```dart
supportedLocales: const [
  Locale('en'),
  Locale('tr'),
],
```

Use `Locale('tr')`. Use `Locale('tr', 'TR')` only when the existing architecture needs
country-specific behavior; do not invent regional variants.

## Laravel ([laravel.md](../../references/laravel.md))

Locale folders: `lang/en/` + `lang/tr/` or `resources/lang/en/` + `resources/lang/tr/`.

```php
// lang/tr/auth.php

return [
    'failed' => 'Bu bilgiler kayıtlarımızla eşleşmiyor.',
    'password' => 'Girilen şifre hatalı.',
    'throttle' => 'Çok fazla giriş denemesi yaptınız. Lütfen :seconds saniye sonra tekrar deneyin.',
];
```

Validation messages:

```text
The :attribute field is required.             -> :attribute alanı zorunludur.
The :attribute must be a valid email address. -> :attribute geçerli bir e-posta adresi olmalıdır.
```

```php
'attributes' => [
    'email' => 'e-posta adresi',
    'password' => 'şifre',
    'phone' => 'telefon numarası',
],
```

Possible `.env` for a Turkish-first app (only when changing defaults is in scope; do not force Turkish
globally in a multilingual app):

```env
APP_LOCALE=tr
APP_FALLBACK_LOCALE=en
```

Filament / admin: `->label('Name')` → `->label(__('ui.name'))` with `ui.name` = `Ad` when that is the
correct domain meaning; reuse an existing key if there is one. Admin action terms:

```text
Create -> Oluştur
Edit -> Düzenle
Delete -> Sil
View -> Görüntüle
Save -> Kaydet
Search -> Ara
Filter -> Filtrele
Export -> Dışa Aktar
Import -> İçe Aktar
```

## Database ([database.md](../../references/database.md))

```text
Translation columns: name_en, name_tr, description_en, description_tr  (fill *_tr, never overwrite English)
JSON field:          {"en": "Food", "tr": "Yemek"}                     (add tr, keep other languages)
Translation table:   categories + category_translations                (insert tr rows)
```

Machine value stays, label is localized: keep `status = "pending"`, display `Bekliyor`; never store
`status = "bekliyor"` unless the application is designed that way.

Slugs: `Name: Electronics`, `Slug: electronics` → display `Ad: Elektronik`. A possible slug
`elektronik` is changed only on request (SEO URLs, inbound links, API routes, deep links, caches).

Stable-key update:

```php
Category::where('slug', 'food')
    ->update(['name' => 'Yemek']);
```

## API errors ([integrations.md](../../references/integrations.md))

```json
{
  "success": false,
  "code": "INVALID_CREDENTIALS",
  "message": "E-posta veya şifre hatalı."
}
```

Only `message` is translated; `success`, `code`, `message` (key) and HTTP status stay.

## Email and push ([communications.md](../../references/communications.md))

```text
Reset Password                   -> Şifrenizi Sıfırlayın   (the reset URL does not change)
New message                      -> Yeni mesaj
Your order has been confirmed.   -> Siparişiniz onaylandı.
```

Payload keys (`type`, `order_id`) stay untranslated.

## Native platform paths ([native-mobile.md](../../references/native-mobile.md))

Android `res/values-tr/strings.xml`; iOS `tr.lproj/Localizable.strings`, `tr.lproj/InfoPlist.strings`.

## Locale tags ([locale-runtime.md](../../references/locale-runtime.md))

Resolve `tr`, `tr-TR` and framework-specific `tr_TR` against the allowlist. Queue/cache tests: run TR
then EN jobs and the reverse in the same worker.

## Runtime leaks ([runtime-leaks.md](../../references/runtime-leaks.md))

- Identifier-shaped placeholder examples in an ASCII-only field (`^[a-zA-Z][a-zA-Z0-9_]*$`): use ASCII
  Turkish `siparis_durumu_sorgula`, `siparis_no`, not `sipariş_no`.
- `{count}` prints `5000`; `{count, number}` prints `5.000` in Turkish.
- CSS `capitalize` turns a status into `İptal Edildi` and depends on `lang` for i/İ; write the casing
  into the translation instead.
- `curl -d '{"name":"Yönetici"}'` from Git Bash / PowerShell 5.1 can store `Y�netici`; send Turkish
  test data from a UTF-8 script file and read it back.

