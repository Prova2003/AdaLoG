# Dataset Selection

**Last updated:** 2026-12-08  
**Status:** Decided for pilot and for the 15-day main matrix (D005/D021-D023). Main matrix is running.

## 1. Selection Criteria

| Criterion | Why | Priority |
|---|---|---|
| License allows academic research/use | Compliance | P0 |
| Runnable on RTX 3060 12 GB, no overnight | Feasibility | P0 |
| Reproducible download/preprocess on Windows | Setup speed / no manual copy | P0 |
| Works with causal LM training | Task fit | P0 |
| Exercises the routing hypothesis (long-range dependency) | Research value | P0 |
| Comparable to common small-LM practice | Defensible reporting | P1 |

## 2. Datasets Used / Planned

| Dataset | Role | Size (actual/planned) | License / source | Status |
|---|---|---|---|---|
| **WikiText-2 raw (char-level)** | Pilot plumbing + early routing comparisons | 10.9M chars; vocab 283 | CC BY-SA 4.0; PyTorch examples raw mirror | **Done (pilot evidence)** |
| **WikiText-103 (word-level)** | Main LM benchmark (standard, comparable) | 103M words; 30k vocab; train 97,689,561 tokens / valid 1,502,104 / test 209,338 (real prep verified) | CC BY-SA 3.0; fast.ai mirror (`wikitext-103.tgz`) | **Main matrix (running)** |
| **PG19-large (book subset, word-level)** | Long-range natural text (books) | 6000 train + 50 valid + 50 test books (~300M words target), tokenized with shared WT103 30k vocab | Project Gutenberg public domain; deepmind-gutenberg GCS bucket | **Main matrix (prep Day 5, then runs)** |
| **Associative recall (synthetic, MQAR-style)** | Decisive controlled routing test | 20k train / 2k valid / 2k test seqs; seq 160; 64 key-value pairs, 16 queries | generated locally (deterministic seed) | **Pilot done (2 seeds) + seed 44 planned** |

**Not used (by decision):** OpenWebText/subset (gated/heavy source risk, download/tokenize overhead not worth it for 15 days) — D023 analysis.

## 3. Why this mix (plain language)

- **WT103** gives a real, standard language-modeling benchmark with numbers people recognize.
- **PG19 books** stress *long-range* context (stories/characters recur over many pages) — exactly where local-only should struggle and a router should help.
- **MQAR associative recall** is the clean proof: the answer is far back in the sequence, so local-only *cannot* solve it, full attention *can*, and the question is whether the 20%-budget router learns to look back. It isolates the mechanism with no data noise.
- **Same 30k vocab for WT103 and PG19** keeps the two natural-text datasets comparable.

## 4. Data Management Rules

- Record source URL, version/date, license in `data/*/meta.json` (written by prep scripts).
- Store raw/processed data in `data/` (gitignored). Do **not** commit data or checkpoints.
- Reproducible prep commands (run on Lab PC, not laptop):
  - `python scripts/prepare_wt103.py`  (downloads/caches; tokenizes; writes `data/processed/wikitext-103-word/`)
  - `python scripts/prepare_pg19.py`    (lists/downloads books; tokenizes with WT103 vocab; writes `data/processed/pg19-word/`)
  - `python scripts/prepare_assoc.py --out-dir data/processed/assoc-rec`
- Keep splits deterministic (seeded). WT103 valid is carved deterministically (1.5% of train paragraphs, seed 42). PG19 splits are disjoint by book id.

## 5. Decision Record

Dataset decisions are recorded as D005 (pilot), D019 (assoc), D021-D023 (main WT103 + PG19-large 15-day plan) in `docs/decision_log.md`.
