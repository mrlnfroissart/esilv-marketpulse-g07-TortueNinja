import pytest

from main import build_market_snapshot


def test_snapshot_contract():
    snapshot = build_market_snapshot()
    assert snapshot["provider"] == "Bloomberg stage - APPROVED_SAMPLE"
    assert snapshot["instrument"]["ticker"] == "AAPL"
    assert snapshot["benchmark"]["ticker"] == "SP500"
    assert snapshot["instrument_base_100"][0]["value"] == pytest.approx(100.0)
    assert snapshot["benchmark_base_100"][0]["value"] == pytest.approx(100.0)
    assert snapshot["relative_performance"] == pytest.approx(
        snapshot["instrument_return"] - snapshot["benchmark_return"]
    )
