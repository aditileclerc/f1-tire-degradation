# Project: Calibrated Tire-Degradation Forecasting for F1 Pit Strategy

## What this is
A research project (targeting SSAC / a KDD sports workshop / arXiv) with one
falsifiable claim: **calibrated** degradation forecasts produce better pit-strategy
decisions than point estimates fed to the same optimizer.

## Architecture
- `src/f1deg/data/`   — FastF1 loading (`load.py`) + confounder cleaning (`clean.py`)
- `src/f1deg/models/` — degradation models (LightGBM baseline, then GRU/TFT)
- `src/f1deg/strategy/`— Monte Carlo race simulator + stop-lap optimizer
- `src/f1deg/eval/`    — calibration metrics (PICP), counterfactual strategy eval
- `configs/`          — YAML experiment configs; methods section maps to these
- `scripts/`          — thin CLI entry points that wire modules together

## Non-negotiable correctness rules (these are where the project dies silently)
1. **Split by `RaceId`, never by lap.** Splitting laps leaks within-stint
   autocorrelation and produces fake-good MAE.
2. **Remove confounders before modeling degradation:** in/out laps, SC/VSC laps,
   lap 1, and the fuel-burn trend. See `configs/default.yaml` flags.
3. **Report calibration, not just point error.** PICP vs nominal is the headline.
4. Frame results as decision quality under *public* information — we don't have
   teams' fuel loads or private tire data. Never claim "we beat real strategists."

## Conventions
- Python 3.11, src layout, `ruff` for lint/format, `pytest` for tests.
- Keep modeling choices in configs, not hardcoded.
- Don't commit data or the FastF1 cache (see .gitignore).

## When unsure
Ask before adding heavy dependencies or new architectures — the model is NOT the
contribution; the uncertainty + evaluation is.
