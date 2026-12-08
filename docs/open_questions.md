# Open Questions

**Last updated:** 2026-12-08  
**Rule:** Questions stay open until resolved by evidence, measurement, supervisor input, or explicit decision.

## Priority Legend

- **P0:** blocks implementation or makes claims invalid
- **P1:** blocks main experiment/run matrix
- **P2:** affects analysis/report quality
- **P3:** nice-to-have / later extension

## Status Legend

| Status | Meaning |
|---|---|
| Open | Not yet resolved |
| Answered | Resolved by evidence/decision; record where |
| Deferred | Not making now; revisit later |

## Open Questions

| ID | Priority | Question | Why it matters | Status | Evidence / answer | Owner |
|---|---|---|---|---|---|---|
| Q001 | P0 | What exact thesis level/format/citation/AI disclosure rules apply? | Affects deliverable and compliance | Open | Supervisor/program instructions | User |
| Q002 | P0 | Is the hard one-branch vs fusion comparison acceptable as the main contribution for supervisor? | Avoids building wrong project | Open | Supervisor confirmation | User |
| Q003 | P0 | What are full lab PC torch/cuda/nvcc details? | Determines training feasibility | Answered | RTX 3060 12GB, torch 2.15.0+cu132, Python 3.12 venv (`E:\AdaLoG\.venv`). `docs/hardware/lab_pc.md` | User |
| Q004 | P0 | What are home PC details? | Secondary role | Answered | GTX 1660 6GB, torch 2.15.0+cu132, Python 3.12 venv (`H:\AdaLoG\.venv`). `docs/hardware/home_pc.md` | User |
| Q005 | P1 | Which dataset(s) for thesis claims? | Eval validity | Answered | Main: WikiText-103 word-level (30k vocab) + PG19-large books (6000, shared vocab) + MQAR associative-recall. WT2 char kept as pilot only. `docs/dataset_selection.md`, D021-D023 | User+Assistant |
| Q006 | P1 | What model/seq/batch fits RTX 3060 (no overnight)? | Feasibility | Answered | 6L d=256 h=4 d_ff=1024 seq=512 batch=32: full ~5.1 step/s, fusion ~2.9, hobr ~3.0; 20k steps/model ~65-113 min; VRAM <6 GB at seq 512. d=384 too slow (2.2 s/step). | Assistant |
| Q007 | P1 | Precise router spec? | Reproducibility | Answered | Gate `p=sigmoid(w_gÂ·LN(x))` per token/layer; deterministic top-k by `p` to select exactly `round(rho*B*T)` global tokens; budget annealed `rho_start=1.0 -> rho` over `rho_anneal_frac`. Threshold mode kept as ablation. `src/models/gpt.py` D018/D020 | Assistant |
| Q008 | P1 | How is hard routing trained? | Stability | Answered | HOBR: STE `g = hard + (p - p.detach())`; output `(1-g)*local + g*global`. Fusion: `(1-p)*local + p*global` on selected set. D018/D020 | Assistant |
| Q009 | P1 | Budget definition? | Claim precision | Answered | Target global-token ratio `rho` (default 0.2). Realized `frac_global` logged per layer (top-k makes it exact by construction). FLOPs/latency budget deferred. | Assistant |
| Q010 | P1 | Does HOBR lose too much local context vs fusion? | Core risk | Partially answered (pilot) | MQAR (2 seeds): HOBR 0.999 acc > fusion 0.912 mean (fusion seed-variant). WT2 seq-512 (2 seeds): fusion PPL 3.305 < HOBR 3.347 (small gap). Main matrix will give stronger evidence. | Assistant |
| Q011 | P2 | Eval tasks beyond perplexity? | Evidence strength | Answered (minimum) | MQAR answer accuracy (decisive long-range retrieval) + LM perplexity (WT103/PG19) + routing stats. Further tasks only if time. | Assistant |
| Q012 | P2 | How many seeds? | Statistical credibility | Answered (plan) | 6 seeds WT103, 3 seeds PG19, 2 seeds seq-1024, 1 scale-check, 3 seeds assoc (D023). Report mean Â± spread; no overclaim. | Assistant |
| Q013 | P2 | Uncertainty estimator ablation? | Extra idea | Deferred | Only after main matrix is stable/complete. | Assistant |
| Q014 | P2 | GitHub repo/remote? | Sync | Answered | `https://github.com/Prova2003/AdaLoG.git` (main). | User |
| Q015 | P3 | Git LFS for PDFs/checkpoints? | Repo size | Open (low) | Checkpoints stay out of git; PDFs currently tracked as normal files. | User |
| Q016 | P1 | Why did HOBR collapse (layers -> 100% global / gate~0)? | Stability | Answered | Threshold-ratchet instability under fixed/threshold selection. Fixed by deterministic top-k (D018) + budget annealing (D020). | Assistant |
| Q017 | P1 | Final dataset/task/size for main matrix? | Main evidence | Answered | WT103 word-level (97.7M train tokens, 30k vocab) 20k steps; PG19-large 6000 books (~300M words, shared vocab) 20k steps; MQAR 8k steps. D021-D023. | User+Assistant |
| Q018 | P1 | Main-matrix results? | Thesis evidence | Open (running) | Collect per-day MATRIX SUMMARY + result.json; aggregate after completion. | User+Assistant |