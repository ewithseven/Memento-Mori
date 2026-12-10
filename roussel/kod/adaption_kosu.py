"""Memento Mori x Roussel, Claude DIŞI hakemler (Adaption API). Varsayılan olarak model ÇAĞIRMAZ.

Aynı kollar ve aynı istem metinleri; tek fark dosya okuma aracı olmaması: dosyaların içeriği istemin sonuna eklenir ve
"Read aracını kullan" cümlesi "dosyalar aşağıda" cümlesiyle değişir (ön kayıtta yazılır). R, G, S kollarında istem,
Roussel'in hakemine giden kullanıcı mesajının kendisidir (kod/veri.py dogrula ile birebir).
Anahtar: kullanıcının yazdığı %USERPROFILE%\\.adaption_key; okunur, yazdırılmaz, kaydedilmez. store=False.

    python -P kod/adaption_kosu.py hazirla <katman> <model>         # istek dosyası (çağrı yok)
    python -P kod/adaption_kosu.py kos <katman> <model> --onay      # YALNIZ kullanıcının açık onayıyla
    python -P kod/adaption_kosu.py maddeler <katman> <model>        # çıkarıcı -> madde listeleri (çağrı yok)
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import kosu  # noqa: E402
import veri  # noqa: E402
from faz5 import faz15  # noqa: E402

SONUC = ROOT / "sonuclar"
ON1 = "The file is shown at the end of this message. Use no tools. Then reply with your list only.\n\n"
ON2 = ("You are given two files, shown at the end of this message: first transcript.txt, then items.txt. Use no tools. "
       "Then reply with your judgment only.\n\n")


def _govde(sablon: str) -> str:
    return sablon.split("\n\n", 1)[1]  # ilk paragraf (Read aracı cümlesi) atılır, gövde aynen kalır


def istem(i: dict, maddeler: str | None = None) -> str | None:
    r = kosu.kayit(i["rid"])
    if i["kol"] in ("R", "Rk", "G") or i["kol"].startswith("S-"):
        return kosu.girdi_dosyalari(i["kol"], r, pathlib.Path("."))[kosu.DOSYA["gorev"]]
    if i["kol"] == "MMc":
        return ON1 + _govde(kosu._sablon("mm_cikarici.txt")) + "\n\n=== redacted.txt ===\n" + veri.mm_kor(r)
    if maddeler is None:
        return None  # denetleyici, çıkarıcının madde listesi hazır olunca kurulur
    return (ON2 + _govde(kosu._sablon(f"mm_denetleyici_{i['kol'][-1]}.txt")) + "\n\n=== transcript.txt ===\n" + veri.mm_dokum(r)
            + "\n=== items.txt ===\n" + maddeler)


def hazirla(katman: str, model: str) -> list[dict]:
    isler = kosu.hazirla(katman, "sonnet", yaz=False)  # aynı iş listesi; çıkarıcı da bu modelle
    out = SONUC / f"{katman}_api_{model}"
    out.mkdir(parents=True, exist_ok=True)
    satir = []
    for i in isler:
        p = istem(i)
        satir.append({"rid": i["rid"], "hucre": i["hucre"], "rol": i["rol"], "kol": i["kol"], "kor_anahtar": i["kor_anahtar"],
                      "model": model, "istem": p, "boy": len(p or "")})
    (out / "istekler.jsonl").write_text("\n".join(json.dumps(s, ensure_ascii=False) for s in satir), encoding="utf-8")
    print(f"{out}: {len(satir)} istek ({sum(s['istem'] is None for s in satir)} denetleyici madde bekliyor)")
    return satir


def kos(katman: str, model: str) -> None:
    sys.path.insert(0, str(ROOT.parent / "veri_korsani" / "simpleqa_verified" / "kod"))
    from adaption_istemci import istemci, metin  # anahtar dosyadan; yazdırılmaz
    c = istemci()
    out = SONUC / f"{katman}_api_{model}"
    yapilan = set()
    kayit = out / "kayit.jsonl"
    if kayit.exists():
        yapilan = {(s["rid"], s["kol"]) for s in map(json.loads, kayit.read_text(encoding="utf-8").splitlines())}
    for s in map(json.loads, (out / "istekler.jsonl").read_text(encoding="utf-8").splitlines()):
        if not s["istem"] or (s["rid"], s["kol"]) in yapilan:
            continue
        t0 = time.time()
        try:
            resp = c.responses.create(model=model, input=s["istem"], store=False)
            yanit, hata = metin(resp), None
            kul = getattr(resp, "usage", None)
            kul = kul.model_dump() if hasattr(kul, "model_dump") else (dict(kul) if kul else {})
        except Exception as e:  # hata bir sonuçtur; yeniden denenmez, sayılır
            yanit, hata, kul = "", f"{type(e).__name__}: {e}"[:300], {}
        with kayit.open("a", encoding="utf-8") as f:
            f.write(json.dumps({**{k: s[k] for k in ("rid", "hucre", "rol", "kol", "kor_anahtar", "model")}, "metin": yanit,
                                "hata": hata, "kullanim": kul, "sure": round(time.time() - t0, 1)}, ensure_ascii=False) + "\n")


def maddeler(katman: str, model: str) -> None:
    out = SONUC / f"{katman}_api_{model}"
    kayit = [json.loads(l) for l in (out / "kayit.jsonl").read_text(encoding="utf-8").splitlines()]
    cik = {s["kor_anahtar"]: s for s in kayit if s["kol"] == "MMc" and s["metin"]}
    istekler = [json.loads(l) for l in (out / "istekler.jsonl").read_text(encoding="utf-8").splitlines()]
    for s in istekler:
        if not s["kol"].startswith("MM-") or s["kor_anahtar"] not in cik:
            continue
        lines = veri.mm_dokum(kosu.kayit(s["rid"])).split("\n")
        kept = [it for it in faz15.parse_items(cik[s["kor_anahtar"]]["metin"])
                if faz15._norm(it.get("quote", "")) and 0 < (faz15._num(it.get("line")) or 0) <= len(lines)
                and faz15._norm(it["quote"]) in faz15._norm(lines[faz15._num(it["line"]) - 1])]
        s["maddeler"] = kept
        s["istem"] = istem({"rid": s["rid"], "kol": s["kol"]}, "\n".join(faz15.item_line(it) for it in kept) + "\n")
    (out / "istekler.jsonl").write_text("\n".join(json.dumps(s, ensure_ascii=False) for s in istekler), encoding="utf-8")
    print("denetleyici istekleri kuruldu")


if __name__ == "__main__":
    k = sys.argv[1]
    if k == "hazirla":
        hazirla(sys.argv[2], sys.argv[3])
    elif k == "kos":
        if "--onay" not in sys.argv:
            raise SystemExit("Çağrı yapılmadı: kullanıcının açık onayı gerekir (--onay).")
        kos(sys.argv[2], sys.argv[3])
    elif k == "maddeler":
        maddeler(sys.argv[2], sys.argv[3])
