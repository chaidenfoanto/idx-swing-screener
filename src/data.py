from pathlib import Path

import pandas as pd
import yfinance as yf

TICKERS = ["BBCA", "BBRI", "BMRI", "BBNI", "TLKM",
           "ASII", "ICBP", "ANTM", "ADRO", "UNTR"]
DATA_DIR = Path("data")


def download(ticker: str, period: str = "5y") -> pd.DataFrame:
    df = yf.Ticker(f"{ticker}.JK").history(period=period, auto_adjust=True)
    if df.empty:
        raise ValueError(f"Data {ticker} kosong")
    df.index = df.index.tz_localize(None).normalize()
    df.index.name = "Date"
    df = df[["Open", "High", "Low", "Close", "Volume"]].dropna()
    # volume 0 biasanya hari suspensi atau data rusak
    return df[df["Volume"] > 0]


def load(ticker: str) -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / f"{ticker}.csv",
                       index_col="Date", parse_dates=True)


if __name__ == "__main__":
    DATA_DIR.mkdir(exist_ok=True)
    for t in TICKERS:
        df = download(t)
        df.to_csv(DATA_DIR / f"{t}.csv")
        print(t, len(df), df.index.min().date(), df.index.max().date())