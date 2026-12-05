# Open Questions

**Last updated:** 2026-12-05 13:00:00 +06:00  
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

| ID | Priority | Question | Why it matters | Status | Evidence needed | Owner | Target date |
|---|---|---|---|---|---|---|---|
| Q001 | P0 | What exact thesis level/format/citation/AI disclosure rules apply? | Affects deliverable and compliance | Open | Supervisor/program instructions | User | ASAP |
| Q002 | P0 | Is the hard one-branch vs fusion comparison acceptable as the main contribution for supervisor? | Avoids building wrong project | Open | Supervisor confirmation | User | ASAP |
| Q003 | P0 | What are full lab PC torch/cuda/nvcc details? | Determines training feasibility | Answered | Verified: RTX 3060 12GB, torch 2.15.0+cu132 in Python 3.12 venv (broken conda base diagnosed, not used). `docs/hardware/lab_pc.md` | User | 2026-12-03 |
| Q004 | P0 | What are home PC disk/torch/cuda/nvcc details? | Determines secondary dev/train role | Answered | Verified: GTX 1660 6GB, torch 2.15.0+cu132 in Python 3.12 venv, CUDA OK. `docs/hardware/home_pc.md` | User | 2026-12-05 |
| Q005 | P1 | Which small dataset can be used legally and reproducibly within 4 weeks? | Data pipeline and eval validity | Partially answered | WikiText-2 used as plumbing baseline (char-level). Final dataset/task for thesis claims still to decide | User+Assistant | Week 2 |
| Q006 | P1 | What model size/seq len/batch fits RTX 3060 with no overnight runs? | Run matrix feasibility | Answered (pilot) | 6-layer d=256 seq=256 batch=32: ~100k tok/s full/local, ~45-65k fusion/hobr, <2.1GB VRAM | Assistant | 2026-12-05 |
| Q007 | P1 | What is the precise router spec (input, logits, temperature, threshold/top-k)? | Implementation and reproducibility | Answered | `src/models/gpt.py`: gate `sigmoid(x @ w_g)`, deterministic top-k selection (k = round(rho*B*T)) per layer, rho=0.2 (D018); threshold mode kept as ablation option | Assistant | 2026-12-05 |
| Q008 | P1 | How will hard routing be trained (STE/Gumbel/other)? | Stability and validity | Answered | STE (`g = p + (hard - p).detach()`) + deterministic top-k selection (D018); stable in lab v4 runs | Assistant | 2026-12-05 |
| Q009 | P1 | What is the budget definition? (ρ ratio, top-k, FLOPs cap?) | Claim 5 is ambiguous | Answered (initial) | Target global-token ratio rho=0.2 via adaptive threshold; FLOPs/latency budget still deferred | Assistant | 2026-12-05 |
| Q010 | P1 | How to handle local-context loss in HOBR? | Major risk vs LoGo fusion | Open | Compare HOBR vs fusion quality on same budget; v4 (top-k): HOBR 5.601 vs fusion 5.403 at frac=0.2 — gap small, need longer runs | Assistant | Week 2-3 |
| Q011 | P2 | Which eval tasks beyond perplexity are feasible in 4 weeks? | Strength of evidence | Open | Runtime/implementation check | Assistant | Week 3 |
| Q012 | P2 | How many seeds/runs are feasible? | Statistical credibility | Open | Measured run time; pilot 500-step runs ~40-90s each | Assistant | Week 3 |
| Q013 | P2 | Should uncertainty estimator be tested as late ablation? | Possible extra contribution | Deferred | Only after core comparison works | Assistant | Week 4 if time |
| Q014 | P2 | Exact git remote/GitHub repo name and visibility? | Cross-PC sync and backup | Answered | `https://github.com/Prova2003/AdaLoG.git`, branch main | User | 2026-12-03 |
| Q015 | P3 | Should we use Git LFS for PDFs/checkpoints? | Repo size management | Open | User preference + repo host limits | User | Week 1 |
| Q016 | P1 | Why did HOBR layer 0 collapse to 100% global while other layers converged? | HOBR stability + fair comparison | Answered | Threshold ratchet instability (gate collapse -> threshold ratchets negative -> eval selection flips). Fixed by top-k selection (D018): lab v4 HOBR ppl 5.601, frac exactly 0.2/layer | Assistant | 2026-12-05 |
| Q017 | P1 | What final dataset/task/size for the main run matrix? | Main evidence validity | Open | Decision after routing stability + throughput measured; options in `docs/dataset_selection.md` | User+Assistant | Week 2 |
