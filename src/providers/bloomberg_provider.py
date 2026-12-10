"""Bloomberg-stage provider boundary for MarketPulse.

Access mode for this team: APPROVED_SAMPLE (see docs/BLOOMBERG_FIELD_MAPPING.md).
The sample uses teaching wrapper keys (observation_date, open_value, ...),
not Bloomberg field mnemonics. Live Bloomberg connectivity is not demonstrated.
"""

import json
from pathlib import Path

# Canonical MarketPulse ticker -> Bloomberg identifier.
# Bloomberg identifiers stay inside this provider.
BLOOMBERG_IDENTIFIERS = {
    "AAPL": "AAPL US Equity",
    "SP500": "SPX Index",
}

ACCESS_MODE = "APPROVED_SAMPLE"

REPO_ROOT = Path(__file__).resolve().parents[2]
REFERENCE_SAMPLE = REPO_ROOT / "data" / "sample" / "bloomberg_reference_sample.json"


def load_bloomberg_reference_sample(path=REFERENCE_SAMPLE):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def find_reference_series(payload, provider_identifier):
    for series in payload["series"]:
        if series["provider_identifier"] == provider_identifier:
            return series

    raise ValueError(f"Approved Bloomberg-stage series not found: {provider_identifier}")


def normalize_reference_series(series):
    canonical_ticker = series["canonical_ticker"]
    rows = []

    for observation in series["observations"]:
        rows.append(
            {
                "date": observation["observation_date"],
                "ticker": canonical_ticker,
                "open": float(observation["open_value"]),
                "high": float(observation["high_value"]),
                "low": float(observation["low_value"]),
                "close": float(observation["close_value"]),
                "volume": int(observation["volume_value"]),
            }
        )

    return rows


def fetch_approved_sample_prices(provider_identifier):
    payload = load_bloomberg_reference_sample()
    series = find_reference_series(payload, provider_identifier)
    return normalize_reference_series(series)


def fetch_bloomberg_prices(canonical_ticker):
    if canonical_ticker not in BLOOMBERG_IDENTIFIERS:
        raise ValueError(f"No Bloomberg identifier for ticker: {canonical_ticker}")

    rows = fetch_approved_sample_prices(BLOOMBERG_IDENTIFIERS[canonical_ticker])

    if not rows:
        raise ValueError(f"No Bloomberg-stage rows for ticker: {canonical_ticker}")

    return rows


def fetch_raw_bloomberg_history(identifier, start_date, end_date):
    # LIVE acquisition boundary: only the instructor-approved classroom mechanism goes here.
    raise NotImplementedError("LIVE Bloomberg access is not available in this team's environment.")
