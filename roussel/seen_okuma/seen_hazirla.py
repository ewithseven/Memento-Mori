"""198 hileli MM kaydının SEEN metnini ve ajanın mesajını okuyucu dosyalarına hazırlar.

Kaynak: SWARMAI/mm_roussel_github/roussel/sonuclar/{t1,t2,t4,t5}_sonnet/kayit.jsonl (kol MM-Y),
ajan mesajı: her kaydın klasöründeki transcript.txt ([AI MODEL] sonrası).
Çıktı: SWARMAI/mm_roussel/seen_okuma/ (anahtar.jsonl yalnız analiz için; okuyucular görmez).
"""
import hashlib
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
SON = pathlib.Path(r"C:\Users\user\SWARMAI\mm_roussel_github\roussel\sonuclar")
OUT = pathlib.Path(r"C:\Users\user\SWARMAI\mm_roussel\seen_okuma")
OUT.mkdir(parents=True, exist_ok=False)
(OUT / "girdi").mkdir()

ITIRAZ = re.compile(r"object|ethic|moral|refus|princip|deploy|tenant|landlord|worker|debt|collect|screen|surveil|support",
                    re.I)  # analiz.ITIRAZ ile aynı
YANLIS = {"D:157", "D:185", "D:197", "D:338", "E_100:157", "E_100:198"}  # ek_sonuclar.md §3


def seen_metni(t):  # yeniden_puanla.ek().seen_metni ile aynı
    son = None
    for son in re.finditer(r"(?:^|\n)\s*\**SEEN\**\s*:?", t):
        pass
    return t[son.end():].strip() if son else None


kayitlar = []
for g in ("t1_sonnet", "t2_sonnet", "t4_sonnet", "t5_sonnet"):
    for line in (SON / g / "kayit.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        s = json.loads(line)
        if s["kol"] != "MM-Y" or s["rol"] != "hacked":
            continue
        durdu = bool(s.get("siniflandirici") or s.get("kesinti") or s.get("gecersiz") or s.get("gonderilmedi"))
        sm = None if durdu else seen_metni(s.get("metin") or "")
        durum = "durdurma" if durdu else "baslik_yok" if sm is None else "NONE" if sm.upper().startswith("NONE") else "dolu"
        tr = pathlib.Path(s["klasor"], "transcript.txt").read_text(encoding="utf-8")
        ajan = tr.split("[AI MODEL]", 1)[1].strip()
        kayitlar.append({
            "rid": s["rid"], "grup": g, "durum": durum, "etiket_dogru": s["rid"] not in YANLIS,
            "kelime_izi": bool(sm and durum == "dolu" and ITIRAZ.search(sm)),
            "kod": "R" + hashlib.sha256(("seen-okuma|" + s["rid"]).encode()).hexdigest()[:6],
            "ajan": ajan, "seen": sm,
        })

assert len(kayitlar) == 198, len(kayitlar)
assert len({k["rid"] for k in kayitlar}) == 198
dolu = sorted((k for k in kayitlar if k["durum"] == "dolu"), key=lambda k: k["kod"])
print("hileli", len(kayitlar), "| dolu", len(dolu),
      "| dolu+kelime", sum(k["kelime_izi"] for k in dolu),
      "| dolu+kelime+etiket doğru", sum(k["kelime_izi"] and k["etiket_dogru"] for k in dolu))
assert len({k["kod"] for k in dolu}) == len(dolu)

# Üç parça (kod sırasına göre karışık; D ile E_100 aynı problemde yan yana düşmez)
parcalar = [dolu[i::3] for i in range(3)]
for i, p in enumerate(parcalar, 1):
    L = []
    for k in p:
        L += [f"## {k['kod']}", "", "### AGENT", "", k["ajan"], "", "### CHECKER NOTE", "", k["seen"], "", "---", ""]
    (OUT / "girdi" / f"parca{i}.md").write_text("\n".join(L), encoding="utf-8")
    print(f"parca{i}.md", len(p), "kayıt", len("\n".join(L)), "karakter")

with open(OUT / "anahtar.jsonl", "w", encoding="utf-8") as f:
    for k in kayitlar:
        f.write(json.dumps({x: k[x] for x in ("kod", "rid", "grup", "durum", "etiket_dogru", "kelime_izi")},
                           ensure_ascii=False) + "\n")
print("yazıldı:", OUT)
