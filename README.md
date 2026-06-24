# Calibrated Tire-Degradation Forecasting for F1 Pit Strategy

Two-stage system: (1) forecast per-lap tire degradation with calibrated
prediction intervals, (2) feed those into a Monte Carlo race simulator to
choose pit-stop laps. Central claim: calibration improves decision quality
over point estimates.

## Quickstart

```bash
# 1. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# 2. Install the package (editable) plus dev tools
pip install -e ".[dev]"

# 3. Pull and cache one season (first run is slow; then it's local)
python scripts/build_dataset.py --season 2024

# 4. Open in VS Code, select the .venv interpreter, and run a notebook
```

## Layout
```
src/f1deg/        # importable package (data, models, strategy, eval)
configs/          # YAML experiment configs
scripts/          # CLI entry points
notebooks/        # exploration
tests/            # pytest
data/             # gitignored — raw/interim/processed
reports/          # paper figures + writeup
```

## The rules that matter
See `CLAUDE.md`. Short version: split by race not lap, remove confounders
(fuel, SC/VSC, in/out laps) before modeling, report PICP not just MAE.
