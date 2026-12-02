# Open Questions

**Last updated:** 2026-12-02 12:16:42 +06:00  
**Rule:** Questions stay open until resolved by evidence, measurement, supervisor input, or explicit decision.

## Priority Legend

- **P0:** blocks implementation or makes claims invalid
- **P1:** blocks main experiment/run matrix
- **P2:** affects analysis/report quality
- **P3:** nice-to-have / later extension

## Open Questions

| ID | Priority | Question | Why it matters | Status | Evidence needed | Owner | Target date |
|---|---|---|---|---|---|---|---|
| Q001 | P0 | What exact thesis level/format/citation/AI disclosure rules apply? | Affects deliverable and compliance | Open | Supervisor/program instructions | User | ASAP |
| Q002 | P0 | Is the hard one-branch vs fusion comparison acceptable as the main contribution for supervisor? | Avoids building wrong project | Open | Supervisor confirmation | User | ASAP |
| Q003 | P0 | What are full lab PC torch/cuda/nvcc details? | Determines training feasibility | Open | `hw_extra.txt` from lab PC | User | 2026-12-02 |
| Q004 | P0 | What are home PC disk/torch/cuda/nvcc details? | Determines secondary dev/train role | Open | `hw_extra.txt` from home PC | User | when home |
| Q005 | P1 | Which small dataset can be used legally and reproducibly within 4 weeks? | Data pipeline and eval validity | Open | Dataset license/card, download test | User+Assistant | Week 1 |
| Q006 | P1 | What model size/seq len/batch fits RTX 3060 with no overnight runs? | Run matrix feasibility | Open | Throughput/VRAM smoke test | Assistant | Week 3 start |
| Q007 | P1 | What is the precise router spec (input, logits, temperature, threshold/top-k)? | Implementation and reproducibility | Open | Design spec v1 + tests | Assistant | Week 1-2 |
| Q008 | P1 | How will hard routing be trained (STE/Gumbel/other)? | Stability and validity | Open | Toy experiments | Assistant | Week 2 |
| Q009 | P1 | What is the budget definition? (`ρ` ratio, top-k, FLOPs cap?) | Claim 5 is ambiguous | Open | Spec + measured logging | Assistant | Week 1 |
| Q010 | P1 | How to handle local-context loss in HOBR? | Major risk vs LoGo fusion | Open | Ablation/fusion baseline | Assistant | Week 2-3 |
| Q011 | P2 | Which eval tasks beyond perplexity are feasible in 4 weeks? | Strength of evidence | Open | Runtime/implementation check | Assistant | Week 3 |
| Q012 | P2 | How many seeds/runs are feasible? | Statistical credibility | Open | Measured run time | Assistant | Week 3 |
| Q013 | P2 | Should uncertainty estimator be tested as late ablation? | Possible extra contribution | Deferred | Only after core comparison works | Assistant | Week 4 if time |
| Q014 | P2 | Exact git remote/GitHub repo name and visibility? | Cross-PC sync and backup | Open | User decision | User | ASAP |
| Q015 | P3 | Should we use Git LFS for PDFs/checkpoints? | Repo size management | Open | User preference + repo host limits | User | Week 1 |
