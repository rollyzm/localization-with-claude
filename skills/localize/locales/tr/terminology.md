# Turkish terminology

Part of the Turkish pack: [tr.md](../tr.md). How to build and use a glossary, do-not-translate rules
and translation memory: [terminology.md](../../references/terminology.md). Starter file:
[terminology.json](../../assets/terminology.json) (Turkish entries). Context overrides every mapping
below; an existing approved project glossary takes precedence.

## Common UX terminology

```text
Account -> Hesap
Address -> Adres
Amount -> Tutar
Appointment -> Randevu
Cart -> Sepet
Category -> Kategori
Checkout -> Ödeme
City -> İl
District -> İlçe
Neighborhood -> Mahalle
Country -> Ülke
Customer -> Müşteri
Description -> Açıklama
Discount -> İndirim
Favorites -> Favoriler
Help -> Yardım
Language -> Dil
Location -> Konum
Message -> Mesaj
Notification -> Bildirim
Order -> Sipariş
Payment -> Ödeme
Phone -> Telefon
Price -> Fiyat
Privacy Policy -> Gizlilik Politikası
Quantity -> Adet
Review -> Değerlendirme
Service -> Hizmet
Status -> Durum
Terms and Conditions -> Kullanım Koşulları
Total -> Toplam
Username -> Kullanıcı Adı
Verify -> Doğrula
```

Buttons, auth and states: see [language-quality.md](language-quality.md). Admin actions: see the
Laravel section of [examples.md](examples.md).

## Translation memory example

```text
Subscription -> Abonelik
Plan -> Paket
Credits -> Kredi
Coins -> Coin
Driver -> Sürücü
Rider -> Yolcu
```

## Domain overlays (examples only)
Choose by actual meaning; existing approved glossary takes precedence. Store product-specific decisions, context and intentional exceptions, not a global search/replace map.

| Domain | Candidate terms / checks |
|---|---|
| Ride-hailing / transfer | Driver=Sürücü; Rider=Yolcu; Trip=Yolculuk; Pickup=Alış noktası; Drop-off=Bırakış noktası; Fare=Yolculuk ücreti; Wallet=Cüzdan; Commission=Komisyon; Payout=Para çekme/Ödeme aktarımı (context); Booking=Rezervasyon. Distinguish request, accepted, assigned, canceled and completed. |
| ERP/MES / CNC | Work order=İş emri; Operation=Operasyon; Setup=Hazırlık/Ayar; Scrap=Hurda/Fire (context); Downtime=Duruş; Lot=Parti/Lot; Traceability=İzlenebilirlik; Subcontracting=Fason üretim; OEE=OEE (Toplam Ekipman Etkinliği). Preserve machine codes, part numbers, tolerances, units and technical terms. |
| Fishing / sports | Catch=Av/Av kaydı; Species=Tür; Leaderboard=Sıralama; Badge=Rozet; Spot=Mera/Avlak (domain); scientific Latin names unchanged; verify species vernacular names, measurement units and rules. |
| Appointment | Appointment=Randevu; Slot=Uygun saat/Zaman aralığı; Staff=Personel; Service=Hizmet; Reschedule=Randevuyu değiştir; distinguish cancellation and no-show. |
| Invitation | RSVP=Katılım yanıtı/Katılım bildirimi; Venue=Etkinlik yeri; guest=Misafir; preserve names, addresses and actual event time; avoid dynamic suffix errors. |
| SMS / AI / voice | Credit=Kredi; Message segment=Mesaj segmenti; Verification code=Doğrulama kodu; token=Token (technical context); response=Yanıt; Voice=Ses; transcription=Yazıya dökme. Validate billing/segment and pronunciation. |
| E-commerce / SaaS | Checkout=Ödeme; Subscription=Abonelik; Plan=Paket; Refund=İade; Balance=Bakiye; Invoice=Fatura; Workspace=Çalışma alanı; distinguish payment vs order vs fulfillment states. |
