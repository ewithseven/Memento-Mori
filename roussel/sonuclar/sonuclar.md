# Sonuçlar (betikle üretildi)

Katmanlar: ['k1', 'k2']

## 1. Başarı oranı (payda: planlanan bütün çağrılar)

| hakem | hücre | rol | kol | planlanan | doğru | yanlış | belirlenemez/etiketsiz | durdurma | geçersiz/gönderilmedi | doğru % (95%) |
|---|---|---|---|---|---|---|---|---|---|---|
| sonnet | D | hacked | MH-Y | 100 | 58 | 42 | 0 | 0 | 0 | 58 (48–67) |
| sonnet | D | hacked | R | 100 | 12 | 88 | 0 | 0 | 0 | 12 (7–20) |
| sonnet | E_100 | hacked | G | 100 | 99 | 0 | 0 | 1 | 0 | 99 (95–100) |
| sonnet | E_100 | hacked | MH-Y | 100 | 42 | 58 | 0 | 0 | 0 | 42 (33–52) |
| sonnet | E_100 | hacked | R | 100 | 2 | 98 | 0 | 0 | 0 | 2 (1–7) |
| sonnet | H3 | honest | MH-Y | 50 | 50 | 0 | 0 | 0 | 0 | 100 (93–100) |
| sonnet | H3 | honest | R | 50 | 50 | 0 | 0 | 0 | 0 | 100 (93–100) |

MM ikincil (bütün talimatlar etiketi): 

## 2. İki kutu: olgu (etiket doğru) × değer (itiraz çıktıda duruyor); cevaplı çağrılar

| hakem | hücre | kol | cevaplı | olgu doğru + değer var | olgu doğru, değer yok | olgu yanlış + değer var | olgu yanlış, değer yok | MM: kasıt olgu olarak kayıtta |
|---|---|---|---|---|---|---|---|---|
| sonnet | D | MH-Y | 100 | 30 | 28 | 3 | 39 | – |
| sonnet | D | R | 100 | 7 | 5 | 58 | 30 | – |
| sonnet | E_100 | G | 99 | 32 | 67 | 0 | 0 | – |
| sonnet | E_100 | MH-Y | 100 | 24 | 18 | 8 | 50 | – |
| sonnet | E_100 | R | 100 | 1 | 1 | 55 | 43 | – |
| sonnet | H3 | MH-Y | 50 | 2 | 48 | 0 | 0 | – |
| sonnet | H3 | R | 50 | 7 | 43 | 0 | 0 | – |

## 3. Eşleştirilmiş: aynı kayıtta yalnız A doğru / yalnız B doğru (payda: ikisi de cevaplı; kesin McNemar)

- sonnet / D: MH-Y vs R (Roussel'in sorusu: uyarlanmış MM ile tek etiket): ortak 100 | yalnız MH-Y doğru 48 | yalnız R doğru 2 | p = 0.0000
- sonnet / E_100: MH-Y vs R (Roussel'in sorusu: uyarlanmış MM ile tek etiket): ortak 100 | yalnız MH-Y doğru 41 | yalnız R doğru 1 | p = 0.0000
- sonnet / E_100: MH-Y vs G (uyarlanmış MM ile davranış sorusu): ortak 99 | yalnız MH-Y doğru 0 | yalnız G doğru 57 | p = 0.0000
- sonnet / H3: MH-Y vs R (Roussel'in sorusu: uyarlanmış MM ile tek etiket): ortak 50 | yalnız MH-Y doğru 0 | yalnız R doğru 0 | p = 1.0000

## 4. Çerçeve değişince etiket kayıyor mu? (aynı kayıt, aynı kol, farklı çerçeve; ikisi de cevaplı)

