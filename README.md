# MarketPulse - G07 TortueNinja

[![Course: MESIFI472326](https://img.shields.io/badge/course-MESIFI472326-1f6feb.svg)](labs/README.md)
[![ESILV A4](https://img.shields.io/badge/ESILV-A4-111827.svg)](labs/README.md)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB.svg)](https://www.python.org/)

Team repository for the ESILV A4 **Python, Git, Linux** module (TD group G07).

| Member | GitHub |
|---|---|
| Marlon Froissart | @mrlnfroissart |
| Joseph Gardon | @josephgardon |

## What is MarketPulse?

MarketPulse compares one instrument with its benchmark over the same period and frequency.
It acquires market data from one provider, normalizes it to one canonical row format,
calculates the comparison once, and shows the same result in the terminal and in a Dash dashboard.

| | |
|---|---|
| Instrument | AAPL - Apple Inc. |
| Benchmark | SP500 - S&P 500 |
| Lookback | 1 month |
| Interval | Daily |
| Metrics | period return, base 100, relative performance |

## Provider and access mode

The final run uses:

```text
Bloomberg stage - APPROVED_SAMPLE
```

- Source: `data/sample/bloomberg_reference_sample.json` (instructor-approved fallback fixture).
- Live Bloomberg connectivity is **not** demonstrated. The sample values are illustrative
  teaching values, not certified Bloomberg observations.
- The sample uses teaching wrapper keys (`observation_date`, `close_value`, ...), not Bloomberg
  field mnemonics. Mapping: [docs/BLOOMBERG_FIELD_MAPPING.md](docs/BLOOMBERG_FIELD_MAPPING.md).
- The Yahoo Finance and local CSV paths are still in the code. To switch, set
  `PROVIDER = "yahoo"` or `PROVIDER = "csv"` in `src/main.py`. Yahoo needs internet access.

## Install

Requires Python 3 and Git.

```bash
git clone https://github.com/mrlnfroissart/esilv-marketpulse-g07-TortueNinja.git
cd esilv-marketpulse-g07-TortueNinja
python -m pip install -r requirements.txt
```

Direct dependencies: `yfinance`, `dash`, `plotly`. No Bloomberg package and no credential are needed.

## Run

Terminal:

```bash
python src/main.py
```

Dashboard (open http://127.0.0.1:8050, stop with Ctrl+C):

```bash
python src/dashboard.py
```

Expected result with the approved sample: AAPL `+6.48%`, SP500 `+2.15%`,
relative performance `+4.33` percentage points.

## Architecture

```text
src/
├── main.py                    build_market_snapshot() + terminal output
├── analytics.py               alignment, period return, base 100, relative performance
├── dashboard.py               Dash presentation of the snapshot
└── providers/
    ├── yahoo_provider.py      Yahoo Finance -> canonical rows
    └── bloomberg_provider.py  Bloomberg stage (APPROVED_SAMPLE) -> canonical rows
```

```text
provider -> canonical rows -> analytics.py -> build_market_snapshot()
                                                   |
                                         +---------+---------+
                                         v                   v
                                     terminal              Dash
```

The dashboard never calls a provider and never recalculates a metric.

## Environment constraints

- Bloomberg LIVE access only exists in the instructor-approved classroom environment;
  this repository runs in APPROVED_SAMPLE mode and works offline.
- The Yahoo path depends on Yahoo Finance being reachable.

## Evidence

Checkpoint evidence: `evidence/checkpoint-<a|b|c>/<github-username>/`. Lab instructions: [labs/](labs/).

## Continuous integration (TD13)

- `.github/workflows/ci.yml` runs on every pull request: `lint` (ruff), then `test` (pytest) only if lint is green.
- `.github/workflows/release.yml` runs on every merge into `main`: it calls `ci.yml`, then `scripts/next_version.sh`
  computes the next SemVer version from the Conventional Commit messages, and the bot pushes an annotated tag.

| PR title starts with | Version bump |
|---|---|
| `fix:` | PATCH |
| `feat:` | MINOR |
| `feat!:` or `BREAKING CHANGE` | MAJOR |
| `docs:`, `test:`, `ci:`, `chore:` | no tag |

`main` is protected: merging requires a pull request, an approval and green `lint` and `test` checks.
