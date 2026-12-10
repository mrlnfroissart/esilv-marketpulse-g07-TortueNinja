import csv
import json
from pathlib import Path

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from providers.bloomberg_provider import ACCESS_MODE as BLOOMBERG_ACCESS_MODE
from providers.bloomberg_provider import fetch_bloomberg_prices
from providers.yahoo_provider import YAHOO_SYMBOLS, fetch_yahoo_prices

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data" / "sample"

# Authorized provider path for this run: "bloomberg", "yahoo" or "csv".
PROVIDER = "bloomberg"
PROVIDER_LABELS = {
    "bloomberg": f"Bloomberg stage - {BLOOMBERG_ACCESS_MODE}",
    "yahoo": "Yahoo Finance via yfinance",
    "csv": "Local CSV sample",
}

LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"
YAHOO_PERIOD = "1mo"
YAHOO_INTERVAL = "1d"


def load_instruments():
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def load_prices():
    with open(DATA_DIR / "prices.csv", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def normalize_price_row(row):
    return {
        "date": row["date"],
        "ticker": row["ticker"],
        "open": float(row["open"]),
        "high": float(row["high"]),
        "low": float(row["low"]),
        "close": float(row["close"]),
        "volume": int(row["volume"]),
    }


def filter_prices(prices, ticker):
    return [row for row in prices if row["ticker"] == ticker]


def get_market_prices(instrument, benchmark):
    if PROVIDER == "bloomberg":
        return (
            fetch_bloomberg_prices(instrument["ticker"]),
            fetch_bloomberg_prices(benchmark["ticker"]),
        )

    if PROVIDER == "yahoo":
        instrument_prices = fetch_yahoo_prices(
            symbol=YAHOO_SYMBOLS[instrument["ticker"]],
            canonical_ticker=instrument["ticker"],
            period=YAHOO_PERIOD,
            interval=YAHOO_INTERVAL,
        )
        benchmark_prices = fetch_yahoo_prices(
            symbol=YAHOO_SYMBOLS[benchmark["ticker"]],
            canonical_ticker=benchmark["ticker"],
            period=YAHOO_PERIOD,
            interval=YAHOO_INTERVAL,
        )
        return instrument_prices, benchmark_prices

    prices = [normalize_price_row(row) for row in load_prices()]
    return (
        filter_prices(prices, instrument["ticker"]),
        filter_prices(prices, benchmark["ticker"]),
    )


def build_market_snapshot():
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    instrument_prices, benchmark_prices = get_market_prices(instrument, benchmark)

    aligned_instrument, aligned_benchmark = align_series(instrument_prices, benchmark_prices)

    instrument_return = calculate_period_return(aligned_instrument)
    benchmark_return = calculate_period_return(aligned_benchmark)
    relative_performance = calculate_relative_performance(instrument_return, benchmark_return)

    return {
        "provider": PROVIDER_LABELS[PROVIDER],
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument": {"ticker": instrument["ticker"], "name": instrument["name"]},
        "benchmark": {"ticker": benchmark["ticker"], "name": benchmark["name"]},
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": relative_performance,
        "instrument_base_100": calculate_base_100(aligned_instrument),
        "benchmark_base_100": calculate_base_100(aligned_benchmark),
    }


def print_market_snapshot(snapshot):
    instrument = snapshot["instrument"]
    benchmark = snapshot["benchmark"]
    instrument_base_100 = snapshot["instrument_base_100"]
    benchmark_base_100 = snapshot["benchmark_base_100"]

    print("=== MarketPulse ===")
    print()
    print(f"Provider   : {snapshot['provider']}")
    print(f"Instrument : {instrument['ticker']} - {instrument['name']}")
    print(f"Benchmark  : {benchmark['ticker']} - {benchmark['name']}")
    print(f"Period     : {snapshot['lookback']}")
    print(f"Interval   : {snapshot['interval']}")
    print()
    print("Comparison")
    print(f"Common observations : {len(instrument_base_100)}")
    print(
        f"Common period       : {instrument_base_100[0]['date']} -> "
        f"{instrument_base_100[-1]['date']}"
    )
    print()
    print("Period return")
    print(f"{instrument['ticker']:<6}: {snapshot['instrument_return']:+.2f}%")
    print(f"{benchmark['ticker']:<6}: {snapshot['benchmark_return']:+.2f}%")
    print()
    print("Relative performance")
    print(
        f"{instrument['ticker']} vs {benchmark['ticker']} : "
        f"{snapshot['relative_performance']:+.2f} percentage points"
    )
    print()
    print("Base 100")
    print(
        f"{instrument['ticker']:<6}: "
        f"{instrument_base_100[0]['value']:.2f} -> {instrument_base_100[-1]['value']:.2f}"
    )
    print(
        f"{benchmark['ticker']:<6}: "
        f"{benchmark_base_100[0]['value']:.2f} -> {benchmark_base_100[-1]['value']:.2f}"
    )


def main():
    snapshot = build_market_snapshot()
    print_market_snapshot(snapshot)


if __name__ == "__main__":
    main()
