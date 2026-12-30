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

## Hasil (diuji pada 1 tahun terakhir)
| Metode | Return 10 hari | Selisih vs rata-rata saham | Rentang 95% |
|---|---|---|---|
| Aturan volume | -0,77% | +0,21% | -1,46% s.d. +1,32% |
| Logistic regression (top 2/hari) | -0,81% | +0,05% | -0,56% s.d. +0,51% |

AUC model: 0,502 (0,5 = acak).

**Kesimpulan:** belum ada bukti aturan maupun model lebih baik daripada
rata-rata saham. Tidak layak dipakai untuk trading.

Catatan: periode uji sudah dilihat saat menguji aturan volume, sehingga
eksperimen lanjutan perlu data uji baru.
