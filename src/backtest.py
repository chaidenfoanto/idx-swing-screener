import pandas as pd

from src.data import TICKERS, load
from src.signals import add_signals

HOLD = 10          # hari bursa
FEE = 0.004        # biaya beli + jual, sesuaikan dengan brokermu
SLIPPAGE = 0.001   # per sisi, asumsi


def add_forward_return(df: pd.DataFrame) -> pd.DataFrame:
    """Sinyal di hari t: beli di Open t+1, jual di Close t+HOLD."""
    out = df.copy()
    buy = out["Open"].shift(-1) * (1 + SLIPPAGE)
    sell = out["Close"].shift(-HOLD) * (1 - SLIPPAGE)
    out["fwd_ret"] = sell / buy - 1 - FEE
    return out


def build_table() -> pd.DataFrame:
    frames = []
    for t in TICKERS:
        df = add_forward_return(add_signals(load(t)))
        df["ticker"] = t
        frames.append(df.dropna(subset=["fwd_ret"]))
    table = pd.concat(frames)
    # pembanding: rata-rata semua saham pada tanggal yang sama
    table["excess"] = (table["fwd_ret"]
                       - table.groupby(level=0)["fwd_ret"].transform("mean"))
    return table


def report(table: pd.DataFrame, name: str) -> None:
    s = table[table["signal"]]
    if s.empty:
        print(f"{name}: tidak ada sinyal")
        return
    print(f"\n== {name} ==")
    print(f"jumlah sinyal        : {len(s)}")
    print(f"rata-rata return     : {s['fwd_ret'].mean():.2%}")
    print(f"median return        : {s['fwd_ret'].median():.2%}")
    print(f"persentase untung    : {(s['fwd_ret'] > 0).mean():.1%}")
    print(f"selisih vs pembanding: {s['excess'].mean():.2%}")


if __name__ == "__main__":
    table = build_table()
    cutoff = table.index.max() - pd.DateOffset(years=1)
    report(table[table.index <= cutoff], "Periode awal (boleh dipakai eksperimen)")
    report(table[table.index > cutoff], "1 tahun terakhir (jangan dipakai tuning)")
