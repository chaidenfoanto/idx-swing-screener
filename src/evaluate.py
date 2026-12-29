import numpy as np
import pandas as pd

from src.backtest import build_table


def bootstrap_ci(excess: pd.Series, n: int = 5000, seed: int = 42):
    """Rentang 95% untuk rata-rata, acak ulang per bulan.

    Sinyal di bulan yang sama saling terkait, jadi tidak diacak satu-satu.
    """
    months = excess.index.to_period("M")
    groups = [g.to_numpy() for _, g in excess.groupby(months)]
    rng = np.random.default_rng(seed)
    means = [
        np.concatenate(
            [groups[i] for i in rng.integers(0, len(groups), len(groups))]
        ).mean()
        for _ in range(n)
    ]
    return np.percentile(means, [2.5, 97.5])


if __name__ == "__main__":
    table = build_table()
    signals = table[table["signal"]].sort_index()
    cutoff = table.index.max() - pd.DateOffset(years=1)
    parts = {
        "periode awal": signals[signals.index <= cutoff],
        "1 tahun terakhir": signals[signals.index > cutoff],
    }
    for name, s in parts.items():
        low, high = bootstrap_ci(s["excess"])
        print(f"{name:17}: n={len(s)}, selisih {s['excess'].mean():.2%}, "
              f"rentang 95% [{low:.2%}, {high:.2%}]")
