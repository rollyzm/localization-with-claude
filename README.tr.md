<p align="center">
  <img src="docs/banner.png" alt="No English left." width="820">
</p>

<h1 align="center">localization-with-claude</h1>

<p align="center">
  <b>Ekranda İngilizce kalmasın.</b><br>
  Uygulamanızı istediğiniz dile çeviren, sonra çeviri dosyalarının "yok" dediği İngilizceyi ekranda bulan bir Claude Code skill'i.
</p>

---

## Uygulamanız %100 çevrilmiş. Ekranda hâlâ İngilizce var.

Gerçek bir Next.js uygulamasında (adlar değiştirildi) anahtar kapsamı %100, ICU hatası 0 çıktı. Admin yerine sıradan bir üyeyle girince ekranda şunlar vardı:

| Kullanıcının gördüğü | Kaynağı |
|---|---|
| `Durum: active` | API'den gelen `{user.planStatus}` doğrudan basılmış; CSS `capitalize` bunu bilinçli bir etiket gibi gösteriyor |
| `check_order_status` | form örneğinde "teknik" diye çevrilmemiş İngilizce değer |
| `Deleted Agent` | `{agent?.name \|\| "Deleted Agent"}`; çevirisi bir satır yukarıda duruyordu |
| `user` | rozette basılan rol değeri |
| `pending`, `completed` | beş tabloda daha ödeme ve randevu durumları |

Bunların hiçbiri çeviri kataloğundan geçmez; anahtar kontrolü göremez. Kaynak dile düşen yedekleme (fallback) de geri kalanını saklar. Bu skill çeviriyi doğru yapar **ve** ardından statik kontrollerin göremediğini, her rol için, çalışan sayfada arar.

## Ne yapar
1. Yığını (React/Next.js, Vue, Angular, Flutter, Laravel, iOS/Android), i18n kütüphanesini, kaynak ve hedef dilleri, rolleri ve metin kaynaklarını çıkarır.
2. Dil paketiyle anlamına göre çevirir: hitap, `{değişken}` çevresindeki dil bilgisi, çoğul kategorileri, noktalama, uzunluk, sağdan sola yazım, `Intl` ile tarih ve para.
3. Sözleşmelere dokunmaz: anahtarlar, ID'ler, enum değerleri, API alanları, yer tutucular olduğu gibi kalır. Kullanıcı içeriği, canlı veri ve yayın siz izin vermeden yasak.
4. Sızıntıları arar: ham enum değerleri, `||` yedek metinleri, örnek placeholder'lar, UI kütüphanesi varsayılanları, kodda biçimlenen tarih/sayı, sabit sayfa başlıkları.
5. Kanıtlar: her kontrol PASS / FAIL / NOT RUN / REVIEW REQUIRED olarak, komut ve çıkış koduyla raporlanır.

## Kurulum

```text
/plugin marketplace add rollyzm/localization-with-claude
/plugin install app-localizer@app-localizer
```

Ya da `skills/localize` klasörünü `~/.claude/skills/localize` altına kopyalayın. Codex, Cursor, Gemini CLI gibi Agent Skills destekleyen araçlarda o aracın skill klasörüne kopyalamanız yeterli.

## Kullanım

```text
Bu uygulamayı Türkçeleştir. Mevcut İngilizceyi koru, API ve veritabanı sözleşmelerine dokunma, testlerle kanıtla.
```

## Dil paketleri

Türkçe (`tr`) paketi gerçek bir üründe kullanıldı. Almanca, Fransızca, İspanyolca, Brezilya Portekizcesi, Arapça, Rusça, Japonca ve Çince paketleri başlangıç sürümü; ana dili konuşan gözden geçirenler arıyoruz. Ayrıntılar: [CONTRIBUTING.md](CONTRIBUTING.md).

## Lisans

[MIT](LICENSE) © 2026 OKUTECH. Bursa'da, Türkçe öncelikli bir ürün geliştirirken [OKUTECH](https://okutech.com.tr) tarafından yazıldı.

Topluluk projesidir; Anthropic tarafından yapılmamış, onaylanmamış ya da desteklenmemiştir. Claude ve Claude Code, Anthropic'in ticari markalarıdır.

<p align="center"><a href="README.md">English</a></p>
