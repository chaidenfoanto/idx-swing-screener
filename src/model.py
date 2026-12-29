import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from src.backtest import HOLD, build_table
from src.evaluate import bootstrap_ci

FEATURES = ["vol_ratio", "close_pos", "ret_5d",
            "ret_20d", "volatility", "dist_ma20"]
TOP_N = 2  # saham yang dipilih per hari


def add_features(table: pd.DataFrame) -> pd.DataFrame:
    out = table.copy()
    close = out.groupby("ticker")["Close"]
    out["ret_20d"] = close.transform(lambda c: c.pct_change(20))
    out["volatility"] = close.transform(
        lambda c: c.pct_change().rolling(20).std())
    out["dist_ma20"] = close.transform(lambda c: c / c.rolling(20).mean() - 1)
    return out.dropna(subset=FEATURES)


def split_by_time(data: pd.DataFrame):
    dates = data.index.unique().sort_values()
    cutoff = dates.max() - pd.DateOffset(years=1)
    before = dates[dates <= cutoff]
    # buang HOLD hari terakhir: hasilnya baru diketahui di periode uji
    train = data[data.index <= before[-HOLD - 1]]
    test = data[data.index > cutoff]
    return train, test


if __name__ == "__main__":
    data = add_features(build_table()).sort_index()
    train, test = split_by_time(data)

    model = make_pipeline(StandardScaler(), LogisticRegression())
    model.fit(train[FEATURES], train["excess"] > 0)

    test = test.copy()
    test["score"] = model.predict_proba(test[FEATURES])[:, 1]
    rank = test.groupby(level=0)["score"].rank(ascending=False, method="first")
    picks = test[rank <= TOP_N]

    low, high = bootstrap_ci(picks["excess"])
    print(f"data latih / uji     : {len(train)} / {len(test)}")
    print(f"AUC (0.5 = acak)     : "
          f"{roc_auc_score(test['excess'] > 0, test['score']):.3f}")
    print(f"return pilihan model : {picks['fwd_ret'].mean():.2%}")
    print(f"selisih vs pembanding: {picks['excess'].mean():.2%} "
          f"[{low:.2%}, {high:.2%}]")
