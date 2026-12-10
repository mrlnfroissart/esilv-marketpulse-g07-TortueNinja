import json

import pytest

from providers.bloomberg_provider import (
    BLOOMBERG_IDENTIFIERS,
    REPO_ROOT,
    fetch_bloomberg_prices,
    find_reference_series,
)


def test_identifiers_mapping():
    assert BLOOMBERG_IDENTIFIERS == {"AAPL": "AAPL US Equity", "SP500": "SPX Index"}


def test_approved_sample_matches_expected_reference():
    path = REPO_ROOT / "data" / "sample" / "bloomberg_reference_expected.json"
    with open(path, encoding="utf-8") as file:
        expected = json.load(file)["rows"]
    rows = fetch_bloomberg_prices("AAPL") + fetch_bloomberg_prices("SP500")
    key = lambda row: (row["ticker"], row["date"])  # noqa: E731
    assert sorted(rows, key=key) == sorted(expected, key=key)


def test_unsupported_ticker_raises():
    with pytest.raises(ValueError):
        fetch_bloomberg_prices("MSFT")


def test_unknown_series_raises():
    with pytest.raises(ValueError):
        find_reference_series({"series": []}, "AAPL US Equity")
