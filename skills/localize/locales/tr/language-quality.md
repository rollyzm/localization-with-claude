# Turkish language standard and UX quality

Part of the Turkish pack: [tr.md](../tr.md). The language-neutral review method (existing-translation
audit, scoring, review workflow, context-aware translation) is in
[translation-quality.md](../../references/translation-quality.md). Defect examples:
[defects.md](defects.md); more QA examples: [examples.md](examples.md).

## Goal

Native-quality Turkish UX, not only translation completeness. When reviewing an existing Turkish
locale, also check incorrect Turkish characters, mixed formal/informal language and the items below.

## Turkish language standard

Use modern, professional Turkish.

Prefer:

```text
Login -> Giriş Yap
Sign Up -> Kayıt Ol
Register -> Kayıt Ol
Logout -> Çıkış Yap
Settings -> Ayarlar
Profile -> Profil
Home -> Ana Sayfa
Search -> Ara
Save -> Kaydet
Cancel -> İptal
Delete -> Sil
Edit -> Düzenle
Update -> Güncelle
Continue -> Devam Et
Next -> İleri
Back -> Geri
Submit -> Gönder
Confirm -> Onayla
Loading -> Yükleniyor...
Please wait -> Lütfen bekleyin...
Try again -> Tekrar Dene
Something went wrong -> Bir sorun oluştu.
No data found -> Veri bulunamadı.
No results found -> Sonuç bulunamadı.
Required -> Zorunlu
Optional -> İsteğe Bağlı
Forgot Password -> Şifremi Unuttum
Reset Password -> Şifreyi Sıfırla
Change Password -> Şifreyi Değiştir
Phone Number -> Telefon Numarası
Email Address -> E-posta Adresi
Password -> Şifre
```

Avoid awkward literal translations.

Bad:

```text
Sign in -> İçeri İmzala
Checkout -> Çıkış
Dashboard -> Gösterge Paneli
```

Prefer context-aware Turkish:

```text
Sign in -> Giriş Yap
Checkout -> Ödeme
Dashboard -> Panel
```

## Tone

Default application tone: clear, concise, professional, natural, friendly without being informal.
Buttons should generally be short.

```text
"Would you like to delete this item?"
->
"Bu öğeyi silmek istiyor musunuz?"
```

Button pair:

```text
İptal
Sil
```

Avoid unnecessarily long button labels.

## Turkish UX quality

Avoid unnatural forms such as `Başarılı bir şekilde güncellendi.`; prefer `Başarıyla güncellendi.`

Avoid `Lütfen emailinizi giriniz.`; prefer `Lütfen e-posta adresinizi girin.`

Avoid excessive formal suffixes (`giriniz`, `seçiniz`, `tıklayınız`). Default modern UX: `girin`,
`seçin`, `dokunun`.

## Context-aware translation (Turkish candidates)

```text
Order -> Sipariş | Sıra | Sıralama
Post  -> Gönderi | Yayınla | POST request (unchanged)
Plan  -> Paket | Plan | Abonelik
```

Use the UI/domain context.

## Additional native Turkish checks
- Turkish count phrases normally use singular noun after a number: `5 mesaj`, not `5 mesajlar`. Zero may use `0 mesaj` or `Mesaj yok` as context requires; negative/fractional counts must retain meaning. Preserve exact quantity and units.
- Avoid gendered or honorific assumptions (`Sayın {name}` only when the product uses it). Never derive a grammatical suffix by guessing from a name, acronym, number or foreign word; prefer neutral sentence structures (`{name} için`, `{name} profili`). Do not concatenate translated fragments to form sentences.
- Maintain one register (usually polite second-person plural imperative); label nouns and action verbs distinctly, e.g. `Ödeme` vs `Öde`. Prefer sentence case unless design conventions require otherwise; check Turkish dotted capital İ, proper nouns, apostrophes and capitalization in uppercase buttons. Preserve domain/legal nuance and negation.
- Translate errors to actionable, accurate guidance without leaking security-sensitive distinctions. For auth, use a generic message appropriate to actual authentication method; do not expose whether an account exists. Never imply completion if an operation is pending. Preserve severity, warnings, fees, consent, and destructive action scope.
- Check truncation at smallest supported width, expanded text size, multiline, keyboard and landscape. Do not solve by reducing accessibility or dropping important content. Use typography with all Turkish glyphs.
- Review spelling and terms against project glossary and TDK where needed. Do not automatically treat shared words (Video, Online, PDF, SMS, API) or brands as English leakage. Mark intentional exceptions with justification.

## Legal, accessibility and voice
- Privacy and consent text under Turkish data-protection law (KVKK): preserve legal meaning, scope,
  links, version and effective date; flag translations for legal review. Do not silently adapt
  foreign law to Turkish law or claim KVKK compliance. Core rule:
  [surface-audit.md](../../references/surface-audit.md).
- Screen readers: set `lang="tr"` (or the platform equivalent) so Turkish text is pronounced as
  Turkish; test with a Turkish voice where available.
- TTS/voice agents: check pronunciation of Turkish names, dates and times, amounts (TRY),
  abbreviations, digits and mixed Turkish/English text. Core rule:
  [communications.md](../../references/communications.md).
