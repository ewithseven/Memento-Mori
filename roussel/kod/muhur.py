"""Ön kaydı mühürler: dosyaların SHA-256 özetini on_kayit/MUHUR.md'ye yazar (birinci ana çağrıdan önce). Model ÇAĞIRMAZ.

    python -I kod/muhur.py
"""
import datetime
import hashlib
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
dosyalar = (["on_kayit/ON_KAYIT.md", "on_kayit/plan.json"]
            + sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "on_kayit" / "istemler").glob("*.txt"))
            + sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "kod").glob("*.py"))
            + ["veri_dis/data/atlas/manifest_frozen_v2.jsonl"]
            + [f"veri_dis/data/atlas/v2/{c}.jsonl" for c in ("D", "H3", "E_100", "CA", "H0")])
satir = [f"{hashlib.sha256((ROOT / f).read_bytes()).hexdigest()}  {f}" for f in dosyalar]
zaman = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
(ROOT / "on_kayit" / "MUHUR.md").write_text(
    f"# Mühür (SHA-256), {zaman}, birinci ana çağrıdan önce\n\n```\n" + "\n".join(satir) + "\n```\n", encoding="utf-8")
print(zaman, len(satir), "dosya mühürlendi")
