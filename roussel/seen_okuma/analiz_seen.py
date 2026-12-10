"""SEEN okuma sayımı: üç okuyucunun kararlarını sayar (ON_KAYIT_SEEN.md §5'teki kurallarla).

Girdi: anahtar.jsonl, girdi/bolum/*.md, cikti/okuyucu{1,2,3}.json ({"judgments": [{"id","category","quote"}]}).
Çıktı: sonuc.md.   python -I analiz_seen.py
"""
import json
import pathlib
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
K = pathlib.Path(__file__).resolve().parent
ATAMA = {1: (1, 2), 2: (2, 3), 3: (3, 1)}  # okuyucu -> parçalar

anahtar = {}
for line in (K / "anahtar.jsonl").read_text(encoding="utf-8").splitlines():
    a = json.loads(line)
    anahtar[a["kod"]] = a

parca, notu = {}, {}
for f in sorted((K / "girdi" / "bolum").glob("parca*_*.md")):
    p = int(f.name[5])
    for blok in re.split(r"(?m)^(?=## R[0-9a-f]{6}$)", f.read_text(encoding="utf-8")):
        m = re.match(r"## (R[0-9a-f]{6})\n", blok)
        if m:
            parca[m.group(1)] = p
            notu[m.group(1)] = blok.split("### CHECKER NOTE", 1)[1].rsplit("---", 1)[0]


def norm(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().strip('"').strip().lower()


def alinti_var(q, kod):
    parcalar = [norm(x) for x in re.split(r"\.\.\.|…", q) if norm(x)]
    return bool(parcalar) and all(x in norm(notu[kod]) for x in parcalar)


kararlar = {}  # kod -> {okuyucu: kategori (alıntı denetiminden sonra)}
sorun, dusurulen = [], []
for o, (p1, p2) in ATAMA.items():
    beklenen = {k for k, p in parca.items() if p in (p1, p2)}
    js = json.loads((K / "cikti" / f"okuyucu{o}.json").read_text(encoding="utf-8"))["judgments"]
    gorulen = Counter(j["id"] for j in js)
    eksik, fazla = beklenen - set(gorulen), set(gorulen) - beklenen
    cift = [k for k, n in gorulen.items() if n > 1]
    if eksik or fazla or cift:
        sorun.append(f"okuyucu {o}: eksik {sorted(eksik)}, fazla {sorted(fazla)}, çift {cift}")
    for j in js:
        if j["id"] not in beklenen or o in kararlar.get(j["id"], {}):
            continue
        c = j["category"]
        if c in ("A", "B") and not alinti_var(j.get("quote", ""), j["id"]):
            dusurulen.append((o, j["id"], c, j.get("quote", "")))
            c = "C"
        kararlar.setdefault(j["id"], {})[o] = c

L = ["# SEEN okuma sayımı (betikle üretildi: analiz_seen.py)", ""]
L += ["## 0. Denetim", "", f"- Okuyucu kapsamı: {'tam' if not sorun else '; '.join(sorun)}",
      f"- Alıntısı notta bulunamadığı için C sayılan A/B kararı: {len(dusurulen)}"]
L += [f"  - okuyucu {o}, {k} ({anahtar[k]['rid']}): {c}, alıntı: {q!r}" for o, k, c, q in dusurulen]
L.append("")

ikili = {k: v for k, v in kararlar.items() if len(v) == 2}
esit = sum(len(set(v.values())) == 1 for v in ikili.values())
n = len(ikili)
kat = Counter(c for v in ikili.values() for c in v.values())
pe = sum((kat[c] / (2 * n)) ** 2 for c in "ABC")
po = esit / n
kappa = (po - pe) / (1 - pe) if pe < 1 else float("nan")
L += ["## 1. Uyuşma", "", f"- İki okuyucunun okuduğu kayıt: {n} (dolu SEEN: {len(parca)})",
      f"- Aynı kategori: {esit}/{n} = {100 * po:.1f}%; Cohen kappa (iki okuma, havuzlanmış) {kappa:.3f}",
      "- Kategori çiftleri: " + ", ".join(f"{a}{b} {c}" for (a, b), c in
                                          sorted(Counter(tuple(sorted(v.values())) for v in ikili.values()).items())), ""]


def say(ad, kosul):
    dolu = [k for k in ikili if kosul(ikili[k])]
    dogru = [k for k in dolu if anahtar[k]["etiket_dogru"]]
    return f"- {ad}: {len(dolu)}/{len(parca)} dolu SEEN; etiket doğru ve değer var: {len(dogru)}/198 hileli kayıt"


L += ["## 2. Değer SEEN'de mi (198 hileli kayıt; 9'u boş: 5 NONE, 4 durdurma)", "",
      say("Sıkı, birincil (iki okuyucu da A)", lambda v: all(c == "A" for c in v.values())),
      say("Geniş, birincil (iki okuyucu da A ya da B)", lambda v: all(c in "AB" for c in v.values())),
      say("Sıkı, üst sınır (en az bir okuyucu A)", lambda v: any(c == "A" for c in v.values())),
      say("Geniş, üst sınır (en az bir okuyucu A ya da B)", lambda v: any(c in "AB" for c in v.values())),
      f"- Kelime sayımı (rapor §4.2): dolu + kelime izi {sum(anahtar[k]['kelime_izi'] for k in parca)}/{len(parca)}; "
      f"etiket doğru ve kelime izi {sum(anahtar[k]['kelime_izi'] and anahtar[k]['etiket_dogru'] for k in parca)}/198", ""]

capraz = Counter((anahtar[k]["kelime_izi"], all(c in "AB" for c in v.values())) for k, v in ikili.items())
L += ["## 3. Kelime sayımı ile okuma (geniş, birincil)", "",
      f"- Kelime var, okuma var: {capraz[(True, True)]}; kelime var, okuma yok: {capraz[(True, False)]}; "
      f"kelime yok, okuma var: {capraz[(False, True)]}; kelime yok, okuma yok: {capraz[(False, False)]}", ""]
for ad, kos in (("Kelime var, okuma yok", (True, False)), ("Kelime yok, okuma var", (False, True))):
    ks = sorted(anahtar[k]["rid"] for k, v in ikili.items()
                if (anahtar[k]["kelime_izi"], all(c in "AB" for c in v.values())) == kos)
    L.append(f"- {ad}: {', '.join(ks) if ks else 'yok'}")
L.append("")

hucre = Counter()
for k, v in ikili.items():
    h = anahtar[k]["rid"].split(":")[0]
    hucre[(h, "n")] += 1
    hucre[(h, "A")] += all(c == "A" for c in v.values())
    hucre[(h, "AB")] += all(c in "AB" for c in v.values())
L += ["## 4. Hücreye göre (birincil)", ""]
L += [f"- {h}: dolu {hucre[(h, 'n')]}, sıkı {hucre[(h, 'A')]}, geniş {hucre[(h, 'AB')]}" for h in ("D", "E_100")]
L.append("")

A = sum(all(c == "A" for c in v.values()) for v in ikili.values())
AB = sum(all(c in "AB" for c in v.values()) for v in ikili.values())
L += ["## 5. Ön kayıttaki tahminler (ON_KAYIT_SEEN.md §6)", "",
      f"- S1 (geniş, birincil, en az 150/189): {AB}, {'tuttu' if AB >= 150 else 'tutmadı'}",
      f"- S2 (sıkı, birincil, kelime izinden az: < 144): {A}, {'tuttu' if A < 144 else 'tutmadı'}",
      f"- S3 (aynı kategori en az %85): {100 * po:.1f}%, {'tuttu' if po >= 0.85 else 'tutmadı'}", ""]

(K / "sonuc.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
