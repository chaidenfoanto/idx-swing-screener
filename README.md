# IDX Swing Screener

Menguji apakah sinyal lonjakan volume berguna untuk swing trade 10 hari bursa.

## Cara menjalankan
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.data
python -m pytest -q
python -m src.backtest
```

Data dalam eksperimen ini diunduh lewat Google Colab memakai yfinance
(format sama dengan `src/data.py`), lalu disimpan di folder `data/`.

## Keterbatasan
- Data Yahoo Finance tidak resmi dan bisa salah.
- Hanya 10 saham, dipilih hari ini (survivorship bias).
- Sinyal bisa tumpang tindih, jadi bukan simulasi portofolio.
- Biaya dan slippage adalah asumsi.
- Bukan saran investasi.
