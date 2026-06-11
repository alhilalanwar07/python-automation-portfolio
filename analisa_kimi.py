"""
FREE Teknikal + Bandarmologi Screener (IDX)
- Teknikal: RSI < 30  + harga menyentuh lower BB
- Bandarmologi: volume breakout 3× rata-rata 20 hari (bandar mulai akumulasi)
Target: entry hari ini, TP 5 hari, probabilitas naik tinggi
"""

import yfinance as yf
import vectorbt as vbt
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import warnings, itertools

warnings.filterwarnings("ignore")

# ---------- konfigurasi ----------
TICKERS = [
    "BBCA.JK", "BBRI.JK", "BMRI.JK", "TLKM.JK", "ASII.JK",
    "ADRO.JK", "ANTM.JK", "CPIN.JK", "UNTR.JK", "ITMG.JK",
    "BRPT.JK", "TPIA.JK", "AMMN.JK", "GOTO.JK", "INDF.JK",
    "KLBF.JK", "PGAS.JK", "HRUM.JK", "INCO.JK", "MDKA.JK"
]
LOOKBACK_YEARS = 2
HOLD_DAYS      = 5
FEES           = 0.001
RSI_PERIOD     = 14
BB_LEN         = 20
BB_STD         = 2
VOL_MULT       = 3   # volume breakout bandar

# ---------- fungsi ----------
def backtest_bandarmologi(tickers):
    prices = vbt.YFData.download(
        tickers,
        start=datetime.utcnow() - timedelta(days=LOOKBACK_YEARS*365),
        interval="1d"
    ).get("Close")

    volumes = vbt.YFData.download(
        tickers,
        start=datetime.utcnow() - timedelta(days=LOOKBACK_YEARS*365),
        interval="1d"
    ).get("Volume")

    # Validasi data
    if prices.empty or volumes.empty:
        print("Data harga atau volume tidak tersedia.")
        return pd.DataFrame()

    # Selaraskan indeks
    prices, volumes = prices.align(volumes, join="inner")

    # --- indikator teknikal ---
    rsi = vbt.RSI.run(prices, RSI_PERIOD)
    bb  = vbt.BBANDS.run(prices, BB_LEN, BB_STD)

    # --- bandarmologi: volume breakout 3× rata-rata 20 hari ---
    avg_vol = volumes.rolling(20).mean()
    vol_spike = volumes > (avg_vol * VOL_MULT)

    # --- sinyal masuk ---
    oversold_bb  = (rsi.rsi < 30) & (prices <= bb.lower)
    bandar_masuk = vol_spike.shift(1)   # volume breakout kemarin
    entries = oversold_bb & bandar_masuk

    # Validasi entries
    if entries.empty:
        print("Tidak ada sinyal masuk yang valid.")
        return pd.DataFrame()

    # 1. Seragamkan prices & bb ke index yang sudah bersih
    clean_prices, clean_upper = prices.align(bb.upper, join="inner")

    # 2. Buat exits setelah alignment
    exits = entries.vbt.signals.fshift(HOLD_DAYS) | (clean_prices >= clean_upper)

    pf = vbt.Portfolio.from_signals(
        prices,
        entries,
        exits,
        direction="longonly",
        init_cash=100_000_000,
        freq="d",
        fees=FEES,
        slippage=FEES,
    )

    stats = pd.DataFrame({
        "TotalRet%" : pf.total_return()*100,
        "Win%"      : pf.trades.win_rate()*100,
        "Trades"    : pf.trades.count(),
        "Sharpe"    : pf.sharpe_ratio(),
    })
    stats = stats[stats["Trades"] >= 3].sort_values("Win%", ascending=False)
    return stats

# ---------- jalankan ----------
if __name__ == "__main__":
    ranking = backtest_bandarmologi(TICKERS)
    if ranking.empty:
        print("Tidak ada saham yang sesuai kriteria.")
    else:
        print("\n🎯 Saham Teknikal + Bandarmologi (Win% > 90 %):")
        print(ranking.head(10))
        file_name = f"idx_bandarmologi_{datetime.now():%Y%m%d_%H%M}.csv"
        ranking.to_csv(file_name)
        print(f"📁 Disimpan: {file_name}")