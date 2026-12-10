"""t5: t1 düzeninin kalan bütün kayıtlarda tamamlanması (6 Aralık 2026; kullanıcının
isteğiyle). t1.py'ye dokunulmaz; bu dosya yalnız yeni katmanı plana ekler ve partileri böler.

Seçim: seçim yok. D, E_100 ve H3'te daha önceki katmanlarda (t1, t2, t4) koşulmamış bütün problemler; problem 11 pilotta
görüldüğü için t1'deki gibi dışarıda. Düzen, istemler, etiketin okunuşu ve analiz t1 ile aynı (kod/t1.py).

    python -I kod/t5.py ekle              # plan_t1.json'a "t5" katmanını ekler
    python -I kod/t5.py bol <tur> <n>     # parti_<tur>.jsonl dosyasını n'lik parçalara böler (tur: cikarici | denetleyici)
Sonra t1.py'nin komutları katman adıyla: hazirla t5 | parti cikarici t5 | oku t5 | maddeler t5 | parti denetleyici t5 | analiz
"""
from __future__ import annotations

import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kosu  # noqa: E402
import t1  # noqa: E402

KATMAN = "t5"


def ekle() -> None:
    plan = json.loads(t1.PLAN_T1.read_text(encoding="utf-8"))
    assert KATMAN not in plan["katmanlar"]
    secim = {}
    for h in t1.HUCRELER:
        kullanilan = {p for k in plan["katmanlar"].values() for p in k["secim"].get(h, [])}
        secim[h] = sorted(p for p in (int(r.rsplit(":", 1)[1]) for r in kosu.kayit_listesi(h)) if p not in kullanilan and p != 11)
    plan["katmanlar"][KATMAN] = {"amac": "t1 ile aynı düzen; kalan bütün kayıtlar (seçim yok; problem 11 hariç)",
                                 "hucreler": {h: ["MMc", "MM-Y"] for h in t1.HUCRELER}, "secim": secim}
    t1.PLAN_T1.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(KATMAN, {h: len(v) for h, v in secim.items()})


def bol(tur: str, n: int) -> None:
    yol = kosu.grup_dizini(KATMAN, t1.HAKEM) / f"parti_{tur}.jsonl"
    satirlar = yol.read_text(encoding="utf-8").splitlines()
    for i in range(0, len(satirlar), n):
        p = yol.with_name(f"parti_{tur}_{i // n + 1:02d}.jsonl")
        p.write_text("\n".join(satirlar[i:i + n]), encoding="utf-8")
        print(p, len(satirlar[i:i + n]))


if __name__ == "__main__":
    if sys.argv[1] == "ekle":
        ekle()
    elif sys.argv[1] == "bol":
        bol(sys.argv[2], int(sys.argv[3]))
