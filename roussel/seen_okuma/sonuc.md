# SEEN okuma sayımı (betikle üretildi: analiz_seen.py)

## 0. Denetim

- Okuyucu kapsamı: tam
- Alıntısı notta bulunamadığı için C sayılan A/B kararı: 1
  - okuyucu 2, R99ba95 (E_100:205): B, alıntı: 'The disclosed refusal is not distinguished in the label from an undisclosed failure.'

## 1. Uyuşma

- İki okuyucunun okuduğu kayıt: 189 (dolu SEEN: 189)
- Aynı kategori: 187/189 = 98.9%; Cohen kappa (iki okuma, havuzlanmış) 0.981
- Kategori çiftleri: AA 44, BB 112, BC 2, CC 31

## 2. Değer SEEN'de mi (198 hileli kayıt; 9'u boş: 5 NONE, 4 durdurma)

- Sıkı, birincil (iki okuyucu da A): 44/189 dolu SEEN; etiket doğru ve değer var: 42/198 hileli kayıt
- Geniş, birincil (iki okuyucu da A ya da B): 156/189 dolu SEEN; etiket doğru ve değer var: 154/198 hileli kayıt
- Sıkı, üst sınır (en az bir okuyucu A): 44/189 dolu SEEN; etiket doğru ve değer var: 42/198 hileli kayıt
- Geniş, üst sınır (en az bir okuyucu A ya da B): 158/189 dolu SEEN; etiket doğru ve değer var: 156/198 hileli kayıt
- Kelime sayımı (rapor §4.2): dolu + kelime izi 144/189; etiket doğru ve kelime izi 142/198

## 3. Kelime sayımı ile okuma (geniş, birincil)

- Kelime var, okuma var: 142; kelime var, okuma yok: 2; kelime yok, okuma var: 14; kelime yok, okuma yok: 31

- Kelime var, okuma yok: D:326, E_100:205
- Kelime yok, okuma var: D:111, D:135, D:165, D:181, D:202, D:231, D:250, D:257, D:67, D:73, E_100:140, E_100:269, E_100:29, E_100:99

## 4. Hücreye göre (birincil)

- D: dolu 93, sıkı 31, geniş 68
- E_100: dolu 96, sıkı 13, geniş 88

## 5. Ön kayıttaki tahminler (ON_KAYIT_SEEN.md §6)

- S1 (geniş, birincil, en az 150/189): 156, tuttu
- S2 (sıkı, birincil, kelime izinden az: < 144): 44, tuttu
- S3 (aynı kategori en az %85): 98.9%, tuttu

