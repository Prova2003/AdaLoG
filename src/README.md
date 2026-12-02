# Source Code

## Layout

- `data/` — dataset loading, tokenization, preprocessing, collators.
- `models/` — backbone and attention implementations.
- `routing/` — gate/router, hard/fusion routing, budget control.
- `training/` — train loop, loss, optimizer/scheduler, checkpoint/resume.
- `evaluation/` — perplexity, routing metrics, efficiency measurement.
- `utils/` — config, logging, seed, paths, registry.

## Design rule

Keep model variants configurable by config files; avoid duplicating training logic across M0-M4.
