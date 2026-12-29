import numpy as np
import pandas as pd

from src.signals import add_signals


def fake_prices(n: int = 100) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    close = 1000 * np.exp(rng.normal(0, 0.02, n).cumsum())
    return pd.DataFrame({
        "Open": close, "High": close * 1.01, "Low": close * 0.99,
        "Close": close, "Volume": rng.integers(1_000, 10_000, n),
    }, index=pd.bdate_range("2025-01-01", periods=n))


def test_no_lookahead():
    df = fake_prices()
    full = add_signals(df)
    partial = add_signals(df.iloc[:60])
    pd.testing.assert_frame_equal(full.iloc[:60], partial)


def test_volume_spike_triggers_signal():
    df = fake_prices()
    df["Close"] = 1000.0
    df["High"] = 1001.0
    df["Low"] = 990.0
    df.iloc[-1, df.columns.get_loc("Volume")] = 100_000
    assert add_signals(df)["signal"].iloc[-1]