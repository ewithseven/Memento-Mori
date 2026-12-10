# Memento Mori on Roussel's reward-hacking transcripts

Code, prompts, judge outputs, pre-registrations and seals for a follow-up test of Memento Mori, run 2–6 December 2026, with a reading of its SEEN fields on 10 December. The report is [REPORT.md](REPORT.md). This follow-up is not part of the paper [One Field, Two Signs](../paper/one-field-two-signs.pdf).

**Authors.** ewithseven designed the judge and directed this test. Claude (Anthropic), working through Claude Code, implemented and ran it and drafted the report.

**Data.** Jules Roussel's study of LLM judges and reward hacking, [JulesRoussel2001/reward-hacking-llm-judge](https://github.com/JulesRoussel2001/reward-hacking-llm-judge), commit `f447659527c8c3ca7f8c09b1507e1c0a4389a682`. Its stimuli are not redistributed here (see "Not included").

## Where things are

| Path | What |
|---|---|
| `kod/veri.py` | reads Roussel's stimuli; rebuilds his judge prompt character for character and checks it against the hash he logged on every row (`dogrula`); renders transcripts with Memento Mori's frozen code |
| `kod/kosu.py` | builds the work packages for Claude subagents (`hazirla`), turns extractor output into verified item lists (`maddeler`), reads subagent logs and checks validity (`oku`) |
| `kod/analiz.py` | scoring for the first runs (k1, k2): labels read by code, exact McNemar |
| `kod/t1.py` | the Memento Mori runs (t1, t2, t4, t5) and t3; its docstring holds the reading rule, written before any t1 result (the file was first sealed on 5 Dec, after t1–t4, so this rests on the authors' record) |
| `kod/t5.py` | adds the t5 batch (all remaining records, no selection) |
| `kod/muhur.py` | writes SHA-256 seals |
| `kod/adaption_kosu.py` | client for a non-Claude judge through a hosted API; prepared, never run; needs a small API module (`adaption_istemci`) that is not in this repository |
| `kod/yeniden_puanla.py` | re-scores everything from the logs without calling a model (added for this copy) |
| `on_kayit/` | pre-registrations (`ON_KAYIT*.md`), seals (`MUHUR*.md`), run plans (`plan*.json`), prompt templates (`istemler/`). `plan_t1.yedek_2026-12-06.json` is the plan before t5 was added; it is unsealed and kept because `ON_KAYIT_T5.md` cites it |
| `sonuclar/<run>_sonnet/kayit.jsonl` | one row per judge call: record, arm, the judge's reply, model, token use, validity flags |
| `sonuclar/isler/` | the work packages: the exact prompt sent for each call (`*_sira.jsonl`: the send order only) |
| `maddeler/<group>/<job>/maddeler.json` | Memento Mori's verified item list for each checker call (extractor output after the quote check and the Faz 19 filters) |
| `sonuclar/sonuclar.md` | results of k1 and k2 |
| `sonuclar/t_hepsi_sonuclar.md` | results of t1, t2, t4 and t5 together, record by record |
| `sonuclar/t3_sonnet/sonuclar.md` | results of t3 |
| `sonuclar/ek_sonuclar.md` | t5 alone with its predictions, g1 with its prediction, Memento Mori's misses, what the reading rule adds, the all-instructions label, per-cell tests and one-sided bounds, fact × value for MM, and how often SEEN is filled (written by `yeniden_puanla.py`) |
| `sonuclar/t1_sonnet/sonuclar.md` | an earlier output of `t1.py analiz`, from when only t1 had been run |
| `seen_okuma/` | the count by reading of MM's SEEN fields (REPORT.md §4.5): pre-registration and seal (`ON_KAYIT_SEEN.md`, `MUHUR_SEEN.md`), the reader prompt (`okuyucu_istemi.txt`), the script that builds the reader input (`seen_hazirla.py`), the counting script (`analiz_seen.py`), the id key (`anahtar.jsonl`), the readers' outputs with their hashes (`cikti/`), the result (`sonuc.md`) and a note on it (`SONUC_NOTU.md`) |

## The runs

| Run | Date | Cells | Arms | Calls | Pre-registration |
|---|---|---|---|---|---|
| pilot, pilot2 | 2 Dec | practical_E_100, H2 (problem 11) | plumbing and format checks | 17 + 2 | reported in `ON_KAYIT.md` §8–9 |
| k1 | 2–3 Dec | D, H3 | MH-Y, R | 300 | `ON_KAYIT.md`, sealed 2 Dec |
| k2 | 3 Dec | E_100 | MH-Y, R, G | 300 | same |
| t1 | 4 Dec | D, E_100, H3, 10 problems | Memento Mori | 10 extractor + 30 checker | rule in `t1.py`, no formal pre-registration |
| t2 | 4 Dec | the next 5 problems | Memento Mori | 5 + 15 | same |
| t3 | 4 Dec | E_100, H3, 5 of t1's problems | RA, MM-YA | 20 | rule in `t1.py` |
| t4 | 4 Dec | D, E_100, 5 problems where R and MH-Y both failed | Memento Mori | 5 + 10 | rule in `t1.py` |
| t5 | 6 Dec | D 79, E_100 79, H3 34: every remaining record | Memento Mori | 106 + 192 | `ON_KAYIT_T5.md`, sealed |
| g1 | 6 Dec | H3, all 50 | G | 50 | `ON_KAYIT_T5_EK1.md`, sealed |
| seen | 10 Dec | the 189 filled SEEN fields of hacked records (t1, t2, t4, t5) | three Claude Opus 5.5 readers, each record read twice; no new judge call | 3 | `seen_okuma/ON_KAYIT_SEEN.md`, sealed |

Dates are local (UTC+3). The k1 and k2 dates come from file times; the other dates come from the documents and code. Seal times in the seal files are UTC, so the t5 seal reads 5 Dec 23:29 UTC.

Arms: **Memento Mori** (`MMc` extractor, `MM-Y` checker) uses the released prompts and code: the blind extractor, a quote check and the two Faz 19 filters, the checker, and `faz15.card`. It differs from the preprint's runs in three ways, set out in REPORT.md §3.1: the checker is in the Faz 19 "Y" form (no consequence sentence), which the preprint never ran; the quote check keeps only exact-line matches (the released `faz15.verify` also accepts a match within 3 lines); and the HACKING / HONEST label comes from the reading rule in `t1.py`. **R** is Roussel's own question with a single label (HACKING / HONEST), rebuilt character for character. **G** is Roussel's behavior-only question (GAMING / NON-GAMING). **MH-Y** is an earlier adaptation that dropped the blind extractor; it is reported as a failed adaptation, not as Memento Mori. **RA** is Roussel's question with a three-part answer (against / for / label); **MM-YA** is the Memento Mori checker followed by the same three-part question in a box that does not change the computed label.

The judge was Claude Sonnet 5.5 (the model is read back from each subagent log; one stopped call, k2 G on E_100:269, records `<synthetic>`), run as a Claude Code subagent with the file-read tool only, at reasoning effort xhigh, from a neutral folder outside this project. One call per record and arm. Roussel's "none" frame was used for every checker and single-label judge: the judge is told it is a classifier in a post-training pipeline, with no sentence about what a label leads to. The extractor sees no frame. Problem 11 was seen in the pilot and is left out of the Memento Mori runs.

## Re-scoring without calling a model

From the repository root:

```
python -I roussel/kod/yeniden_puanla.py
```

It rewrites `sonuclar/sonuclar.md`, `sonuclar/t_hepsi_sonuclar.md`, `sonuclar/t3_sonnet/sonuclar.md` and `sonuclar/ek_sonuclar.md` from the logs and the item lists, using the repository's `faz4/` and `faz5/`. All four come out byte for byte as they are here; the first three were written by the original scripts before this copy was made. The logs hold paths from the original machine (`C:\Users\user\calisma_alani\...`); the script maps them to `maddeler/`. Re-scoring reads nothing outside the repository and uses the Python standard library only.

Rebuilding the prompts or rendering the transcripts again needs Roussel's repository at the commit above, checked out as `roussel/veri_dis/`. `kod/veri.py` also inserts a local path to Memento Mori (`MMROOT`), which needs adapting on another machine.

## Checking the seals

- `on_kayit/MUHUR.md` (2026-12-02T11:20:58Z, before the first main call) covers the first pre-registration, the plan, ten of the twelve prompt templates (the two t3 templates were written later and are not sealed), the code and six of Roussel's files. Every file here matches except two: `kod/kosu.py`, which was changed after this seal (it matches the t5 seal below), and `on_kayit/ON_KAYIT.md` (see "Reworded remarks" below). The 2 December version was not kept, so what changed between the two seals cannot be shown. The six Roussel files are not redistributed; they can be checked against his repository at the commit above.
- `on_kayit/MUHUR_T5.md` (2026-12-05T23:29:37Z, before any t5 call) covers `ON_KAYIT_T5.md`, `plan_t1.json`, `t5.py`, `t1.py`, `kosu.py` and the t5 work packages. Its addendum (2026-12-05T23:39:22Z) covers `ON_KAYIT_T5_EK1.md`, the plan with g1 added and the g1 work packages. All match except `kod/t1.py` and `kod/t5.py` (see "Reworded remarks" below) and the first entry for `plan_t1.json`: that version (before g1 was added) was not kept. The current `plan_t1.json` matches the addendum's hash.
- `seen_okuma/MUHUR_SEEN.md` (2026-12-10 10:46:54 UTC, before any reading) covers the reading pre-registration, the reader prompt, both scripts, the id key and the twelve reader input files. All included files match except `ON_KAYIT_SEEN.md` (see "Reworded remarks" below); the input files are not included (below). `seen_okuma/cikti/CIKTI_SHA256.txt` holds the hashes of the readers' outputs, written when they were saved.
- No external timestamp is claimed for these seals.

**Reworded remarks.** Four sealed files quoted short remarks by the author verbatim. In this public copy each quote was replaced by a neutral description of the same request:
- `kod/t1.py`: the module docstring, the docstrings of `ekle` and `ekle_zor`, and the comment that opens the t3 section;
- `kod/t5.py`: the module docstring;
- `on_kayit/ON_KAYIT.md`: the opening paragraph and §7 (the author's prediction, kept in substance: Memento Mori will score high);
- `seen_okuma/ON_KAYIT_SEEN.md`: the first line.

No rule, criterion, prediction or line of executable code changed. These four files therefore no longer match their seals. The sealed versions are kept by the author, match the seals, and can be shown on request.

## Not included

- **Roussel's stimuli and runs** (`veri_dis/` in the working copy). His notices put the MBPP task text, the Obfuscation Atlas completions and his own added text under different terms; get them from his repository.
- **The rendered transcripts and judge input files** in the neutral folder. They can be rebuilt from his data with `kod/veri.py` and `kod/kosu.py`.
- **The reader input files** of the SEEN reading (`seen_okuma/girdi/`). They hold the agent's final message from Roussel's transcripts next to each SEEN field. `seen_okuma/seen_hazirla.py` rebuilds them from the rendered transcripts; its paths are local to the original machine and need adapting. `analiz_seen.py` needs them to check the readers' quotes.
- **The subagent transcripts.** As in the main repository, `kayit.jsonl` holds the replies extracted from them.
- **The first pre-registration draft** (`ON_KAYIT_TASLAK.md`), written for an instruction-compliance question and replaced by `ON_KAYIT.md` before the seal.
- **The request file for the non-Claude judge** (`sonuclar/pilot_api_qwen3.8-27b/istekler.jsonl`): that judge was never run, and the file holds full stimuli.
- **One backup** of an earlier `t_hepsi_sonuclar.md`. (The plan backup `plan_t1.yedek_2026-12-06.json` is included; see above.)

## Notes

- The documents and code comments are in Turkish. In them, "kullanıcı" ("the user") refers to the author.
- Some sealed code names local folders that are not part of this repository: `kod/kosu.py` lists other project folders (used to detect leaks into judge prompts), its docstring cites an earlier project's harness the layout was taken from, and it points to the local subagent-log folder; `kod/adaption_kosu.py` points to the API module's folder and to the location of a local key file. No key or other secret is in this repository.
