# Checkpoint C - Marlon Froissart (mrlnfroissart)

Team repository: mrlnfroissart/esilv-marketpulse-g07-TortueNinja

Final provider / access mode: **Bloomberg stage - APPROVED_SAMPLE**. The data comes from the
instructor-approved fallback fixture `data/sample/bloomberg_reference_sample.json`.
Live Bloomberg connectivity is not demonstrated by this evidence.

## 01_final_market_data.png
`python src/main.py` on the merged team `main`. The terminal path consumes `build_market_snapshot()`
and shows the access mode honestly: `Bloomberg stage - APPROVED_SAMPLE`. Instrument AAPL - Apple Inc.,
benchmark SP500 - S&P 500, lookback 1 month, interval Daily. 21 common observations from
2026-09-01 to 2026-09-30. AAPL +6.48%, SP500 +2.15%, relative performance +4.33 percentage points.
Base 100: AAPL 100.00 -> 106.48, SP500 100.00 -> 102.15. The Bloomberg identifiers
(`AAPL US Equity`, `SPX Index`) stay inside `src/providers/bloomberg_provider.py`; the rows reaching
`analytics.py` use the canonical tickers.

## 02_dash_dashboard.png
`python src/dashboard.py` opened at http://127.0.0.1:8050. `dashboard.py` imports
`build_market_snapshot()` and only formats its values: no provider call and no return formula.
It shows the provider, instrument, benchmark, lookback and interval, the three performance values
(+6.48%, +2.15%, +4.33 pts) and one base-100 chart with both series starting at 100.
The values are identical to the terminal output.

## 03_final_pull_request.png
PR #15 `feat: add Bloomberg provider boundary`, opened by me from `marlon` into `main`.
It adds `src/providers/bloomberg_provider.py` (APPROVED_SAMPLE mode, wrapper keys mapped to the
canonical row contract, canonical tickers preserved), and `build_market_snapshot()` in `src/main.py`
with the terminal consuming the snapshot. The normalized rows match
`data/sample/bloomberg_reference_expected.json` row for row. Reviewed and approved by josephgardon,
then merged.

My other TD09-TD12 PRs: #16 `feat: add MarketPulse Dash dashboard` and #17
`chore: prepare MarketPulse final release` (cleanup, requirements, README, fresh-run check).

## 04_reproducible_run.png
Fresh clone of the final team `main` into a separate folder (`marketpulse-final-repro`), new
virtual environment, `python -m pip install -r requirements.txt` (ends with "Successfully installed"),
then `python src/main.py`. The application runs with the same result as in 01, using only the
documented steps from the README and no credential.
