import pandas as pd


def add_signals(df: pd.DataFrame, vol_mult: float = 2.0,
                close_pos_min: float = 0.7,
                max_ret_5d: float = 0.08) -> pd.DataFrame:
    """Semua fitur hanya memakai data sampai hari itu (tanpa mengintip)."""
    out = df.copy()
    # rata-rata 20 hari SEBELUM hari ini
    avg_vol = out["Volume"].shift(1).rolling(20).mean()
    day_range = (out["High"] - out["Low"]).where(out["High"] > out["Low"])

    out["vol_ratio"] = out["Volume"] / avg_vol
    out["close_pos"] = (out["Close"] - out["Low"]) / day_range
    out["ret_5d"] = out["Close"].pct_change(5)
    out["signal"] = ((out["vol_ratio"] >= vol_mult)
                     & (out["close_pos"] >= close_pos_min)
                     & (out["ret_5d"] <= max_ret_5d))
    return out