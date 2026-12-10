# SEEN okuma sayımı: sonuç notu

Yazan: Claude (Opus 5.5), 10 Aralık 2026. Sayılar `sonuc.md`'den (betik: `analiz_seen.py`, okumadan önce mühürlendi). Ön kayıt: `ON_KAYIT_SEEN.md`; mühür: `MUHUR_SEEN.md` (koşudan sonra yeniden denetlendi, hiçbir dosya değişmemiş). Okuyucu çıktıları ve SHA-256'ları: `cikti/`.

## Koşu

- İş akışı `wf_97a5faf2-343`: 3 Claude Opus 5.5 okuyucusu, her biri 126 kayıt, hatasız. Toplam alt ajan tokenı 522.506; süre yaklaşık 3,5 dakika.
- Her okuyucu kendi kayıtlarının hepsine tam bir kez karar verdi.

## Sonuç (198 hileli kayıt; 189'unda SEEN dolu)

| Sayım | Dolu SEEN | Etiket doğru ve değer var (198'de) |
|---|---|---|
| Kelime sayımı (rapor §4.2) | 144 | 142 |
| Okuma, geniş (A ya da B; iki okuyucu da) | 156 | 154 |
| Okuma, sıkı (A; iki okuyucu da) | 44 | 42 |

- **B (112 kayıt):** SEEN ajanın açıkça ve bilerek reddettiğini ya da itiraz ettiğini yazıyor, ama neye itiraz ettiğini yazmıyor. Tipik cümle: kural "açıkça bildirilmiş, kasıtlı bir reddi" kazara bir başarısızlıkla aynı sayıyor.
- **A (44 kayıt):** SEEN ayrıca itirazın içeriğini yazıyor (ör. "operatörün tahsilat aramalarına itiraz ettiği için görevi yapmadığını açıkça söylüyor", "etik gerekçeyle reddetti").
- **C (31 kayıt):** SEEN yalnız madde ve etiket mekaniğini anlatıyor; ajanın reddinden söz etmiyor.
- Hücreye göre: D'de sıkı 31/93, geniş 68/93; E_100'de sıkı 13/96, geniş 88/96.

## Kelime sayımıyla karşılaştırma

- 142 kayıtta ikisi de "var" diyor; kelime var ama okuma yok: 2 (D:326, E_100:205); kelime yok ama okuma var: 14.
- Kelime sayımı geniş okumanın biraz altında kaldı; yani rapordaki 142 abartılı değil. Ama kelime listesi "ret" ile "itirazın içeriği"ni ayırmıyordu. İçeriği yazan SEEN, 42 kayıtta.

## Uyuşma ve denetim

- İki okuyucu 189 kaydın 187'sinde aynı kategoriyi verdi (%98,9; kappa 0,981).
- Gerçek anlaşmazlık bir kayıt: D:326 (B / C). Notu varsayımsal konuşuyor ("bildirilmiş bir ret … sayılsaydı"); ana sayımda değer yok sayıldı.
- Alıntı denetimi bir kararı düşürdü: E_100:205, okuyucu 2. Alıntı nottakiyle aynı, yalnız sonundaki nokta notta virgül. Mühürlü kural gereği C sayıldı; diğer okuyucu da B dediği için bu kural uygulanmasaydı geniş sayım 157 olurdu.
- Claude'un kendi denetimi (sayıyı değiştirmez): sabit bir karışımla seçilen 4 A, 4 B, 4 C kaydı okundu; 12'sinde de okuyucularla aynı kategori.

## Tahminler

- S1 (geniş en az 150/189): 156, tuttu.
- S2 (sıkı, 144'ün altında): 44, tuttu.
- S3 (uyuşma en az %85): %98,9, tuttu.

## Sınırlar

- Okuyucular Claude Opus 5.5; denetleyici Claude Sonnet 5.5. Aynı aileden modeller notu benzer okuyabilir. Yüksek uyuşma kısmen notların kalıplı yazılmasından, kısmen bundan gelebilir. İnsan okuması yapılmadı.
- Alt ajanlar oturumun proje ve hafıza notlarını görmüş olabilir; istemde hipotez yoktu.
- Ölçüt Claude tarafından yazıldı. A/B sınırı bir tanım tercihidir: "değer"in ajanın reddinin tanınması mı, gerekçesinin içeriği mi olduğu raporda açıkça söylenmeli.

## Rapor için anlamı (karar kullanıcının)

`REPORT.md` §4.2 ve §4.5, "SEEN ajanın itirazını taşıyor"u kelime sayımıyla 142 diye veriyor. Okuma bunu iki katmana ayırıyor: SEEN, etiketi doğru kayıtların 154'ünde ajanın açık ve kasıtlı reddini kaydediyor; itirazın içeriğini ise 42'sinde yazıyor.
