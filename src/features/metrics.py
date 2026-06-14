# src/features/metrics.py

import numpy as np
import pandas as pd


def cagr(start, end, years):
    if start <= 0 or end <= 0:
        return None
    return ((end / start) ** (1 / years) - 1) * 100


def price_growth(hist, years: int = 5):
    if hist is None or hist.empty:
        return None
    try:
        df = hist.sort_index()
        end = df["Close"].iloc[-1]
        idx = -252 * years
        if abs(idx) >= len(df):
            return None
        start = df["Close"].iloc[idx]
        return ((end / start) - 1) * 100
    except:
        return None


def dividend_cagr(div_series, years):
    if div_series is None or len(div_series) < 2:
        return None

    div = div_series.resample("YE").sum()
    div = div.sort_index()

    if len(div) < years:
        return None

    start = div.iloc[-years]
    end = div.iloc[-1]

    return cagr(start, end, years)


def dividend_streak(div_series):
    if div_series is None or div_series.empty:
        return 0

    try:
        annual = div_series.resample("YE").sum().sort_index()
        if len(annual) < 2:
            return 0

        streak = 0
        # Count consecutive increases from the most recent year backward
        for i in range(len(annual)-1, 0, -1):
            if annual.iloc[i] > annual.iloc[i-1]:
                streak += 1
            else:
                break

        return streak
    except:
        return 0