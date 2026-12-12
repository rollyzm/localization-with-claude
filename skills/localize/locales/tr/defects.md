# Turkish translation defects: examples

Turkish examples for the 13 categories in [defect-taxonomy.md](../../references/defect-taxonomy.md)
(same numbering). Part of the Turkish pack: [tr.md](../tr.md).

## Translation Quality Categories

Classify problematic translations into these categories.

### 1. Literal / Machine Translation

Example:

Bad:

```text
Your changes have been saved successfully.
->
Değişiklikleriniz başarılı bir şekilde kaydedildi.
```

Prefer:

```text
Değişiklikleriniz başarıyla kaydedildi.
```

Bad:

```text
Something went wrong.
->
Bir şeyler yanlış gitti.
```

Prefer:

```text
Bir sorun oluştu.
```

Bad:

```text
No records found.
->
Hiçbir kayıt bulunmuş değil.
```

Prefer:

```text
Kayıt bulunamadı.
```

---

### 2. Wrong Context

Check words that can have several meanings.

Examples:

```text
Order
Post
Plan
Check
Apply
Charge
Balance
Driver
Request
```

Examples of context mistakes:

```text
Order -> Sıra
```

when it actually means:

```text
Sipariş
```

```text
Post -> Posta
```

when it means:

```text
Gönderi
```

```text
Plan -> Plan
```

when the UI actually means a subscription package:

```text
Paket
```

Always inspect the screen, feature, key name, surrounding strings, or source usage before deciding.

---

### 3. Inconsistent Terminology

Search for multiple Turkish translations of the same concept.

Example:

```text
Subscription
-> Abonelik
-> Üyelik
-> Paket
```

Determine which one is correct in the product context and standardize it.

Other common consistency checks:

```text
Login
Giriş
Giriş Yap

Sign Up
Kayıt
Kaydol
Kayıt Ol

Delete
Sil
Kaldır

Save
Kaydet
Kayıt Et
```

Prefer one consistent UX term unless context genuinely differs.

Build and maintain a terminology map.

---

### 4. Overly Formal Turkish

Flag unnecessarily formal UI language.

Avoid by default:

```text
Giriniz
Seçiniz
Tıklayınız
Kaydediniz
Devam ediniz
```

Prefer modern UX Turkish:

```text
Girin
Seçin
Dokunun
Kaydedin
Devam Edin
```

Exceptions are allowed for legal, governmental, or intentionally formal products.

---

### 5. Awkward Turkish

Rewrite translations that are technically understandable but sound unnatural.

Examples:

Bad:

```text
Hesabınıza giriş yapmanız gerekmektedir.
```

Prefer:

```text
Devam etmek için giriş yapın.
```

Bad:

```text
İşlem gerçekleştirilemedi.
```

Prefer, when context allows:

```text
İşlem tamamlanamadı.
```

Bad:

```text
Herhangi bir sonuç mevcut değildir.
```

Prefer:

```text
Sonuç bulunamadı.
```

---

### 6. Wrong UI Length

Review translations that may overflow buttons, tabs, chips, menus, or navigation bars.

Examples:

Instead of:

```text
Değişiklikleri Kaydet
```

a compact button may use:

```text
Kaydet
```

Instead of:

```text
Uygulamadan Çıkış Yap
```

prefer:

```text
Çıkış Yap
```

Do not shorten important legal or explanatory content merely to fit.

If a string is visibly constrained, prefer concise natural Turkish.

---

### 7. Capitalization Quality

Do not blindly copy English Title Case.

Bad:

```text
Şifreyi Değiştir
```

is fine for a button/title depending on product style.

But avoid unnatural title capitalization like:

```text
Hesap Ayarlarını Güncellemek İçin Buraya Dokunun
```

Prefer sentence-style Turkish where appropriate:

```text
Hesap ayarlarını güncellemek için buraya dokunun.
```

Follow the application's existing design convention consistently.

---

### 8. Punctuation and Spacing

Check:

- double spaces
- missing punctuation
- spaces before punctuation
- repeated exclamation marks
- inconsistent ellipsis
- incorrect apostrophe use
- unnecessary English punctuation conventions

Prefer:

```text
Yükleniyor...
```

not inconsistent variants such as:

```text
Yükleniyor..
Yükleniyor …
Yükleniyor....
```

unless the design system specifies otherwise.

---

### 9. Turkish Character Quality

Detect ASCII-style Turkish:

```text
Sifre
Giris
Cikis
Iptal
Guncelle
```

Replace user-facing text with:

```text
Şifre
Giriş
Çıkış
İptal
Güncelle
```

Do not modify identifiers, slugs, code keys, or URLs simply because they omit Turkish characters.

---

### 10. Mixed Language

Detect screens such as:

```text
Profil
Edit Profile
Şifre
Save Changes
```

A Turkish locale should not contain accidental English UI unless the term is intentionally kept in English.

Review:

- menus
- empty states
- validation errors
- dialogs
- tooltips
- snackbars
- loading states
- native permission descriptions
- admin UI
- emails
- push notifications

---

### 11. Placeholder Quality

Also review **example values** in input placeholders. Identifier-shaped examples (`check_order_status`, `order_id`, `https://api.example.com/orders`) are examples for the user, not contracts, and are easy to leave in English. Localize within the field's validation rule: ASCII-only identifier fields get ASCII Turkish (`siparis_durumu_sorgula`, `siparis_no`). Keep protocol examples (`Authorization`, `Bearer …`).


Existing Turkish text may contain correct wording but broken placeholders.

Source:

```text
Hello :name, you have :count messages.
```

Bad Turkish:

```text
Merhaba, :isim. :adet mesajınız var.
```

Correct:

```text
Merhaba :name, :count mesajınız var.
```

Placeholder names must remain identical.

---

### 12. Grammar and Turkish Suffixes

Review variable-based strings where Turkish suffixes can become unnatural.

Example:

```text
{name}'s profile
```

Do not blindly create:

```text
{name}'ın profili
```

because the correct suffix changes according to the name.

Prefer structures that avoid dynamic suffix problems:

```text
{name} profili
```

or rewrite the sentence naturally.

Be especially careful with:

```text
'ın
'in
'un
'ün
'a
'e
'da
'de
```

when attached to dynamic values.

---

### 13. Product-Specific Terminology

Do not replace established product/domain vocabulary with dictionary translations.

Examples:

For ride-hailing:

```text
Driver -> Sürücü
Rider -> Yolcu
Trip -> Yolculuk
Fare -> Ücret
```

For e-commerce:

```text
Checkout -> Ödeme
Cart -> Sepet
Order -> Sipariş
```

For dating apps:

```text
Match -> Eşleşme
Like -> Beğeni
Boost -> Boost
```

`Boost` may intentionally remain untranslated if it is a branded/product feature.

For SaaS:

```text
Workspace -> Çalışma Alanı
Dashboard -> Panel
Plan -> Paket / Plan
```

Use product context, not a fixed dictionary.

---

