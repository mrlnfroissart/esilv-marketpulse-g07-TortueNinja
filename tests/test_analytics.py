import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_daily_returns,
    calculate_period_return,
    calculate_relative_performance,
)


@pytest.fixture
def aapl_prices():
    return [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 100.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 105.0},
        {"date": "2026-09-03", "ticker": "AAPL", "close": 110.0},
    ]


def test_calculate_period_return_nominal(aapl_prices):
    assert calculate_period_return(aapl_prices) == pytest.approx(10.0)


def test_calculate_period_return_known_value():
    prices = [{"close": 250.0}, {"close": 262.5}]
    assert calculate_period_return(prices) == pytest.approx(5.0)


def test_calculate_period_return_single_row_is_zero():
    assert calculate_period_return([{"close": 42.0}]) == 0


def test_calculate_base_100_starts_at_100(aapl_prices):
    result = calculate_base_100(aapl_prices)
    assert result[0]["value"] == pytest.approx(100.0)
    assert result[-1]["value"] == pytest.approx(110.0)


@pytest.mark.parametrize(
    ("instrument_return", "benchmark_return", "expected"),
    [(5.0, 2.0, 3.0), (1.0, 4.0, -3.0), (0.0, 0.0, 0.0)],
)
def test_calculate_relative_performance(instrument_return, benchmark_return, expected):
    result = calculate_relative_performance(instrument_return, benchmark_return)
    assert result == pytest.approx(expected)


def test_align_series_keeps_only_common_dates(aapl_prices):
    benchmark = [
        {"date": "2026-09-02", "ticker": "SP500", "close": 6600.0},
        {"date": "2026-09-03", "ticker": "SP500", "close": 6650.0},
        {"date": "2026-09-04", "ticker": "SP500", "close": 6700.0},
    ]
    aligned_instrument, aligned_benchmark = align_series(aapl_prices, benchmark)
    assert [row["date"] for row in aligned_instrument] == ["2026-09-02", "2026-09-03"]
    assert [row["date"] for row in aligned_benchmark] == ["2026-09-02", "2026-09-03"]


def test_calculate_daily_returns_known_values(aapl_prices):
    result = calculate_daily_returns(aapl_prices)
    assert [row["date"] for row in result] == ["2026-09-02", "2026-09-03"]
    assert [row["value"] for row in result] == pytest.approx([5.0, (110 / 105 - 1) * 100])


def test_calculate_period_return_empty_series_raises():
    with pytest.raises(ValueError):
        calculate_period_return([])
