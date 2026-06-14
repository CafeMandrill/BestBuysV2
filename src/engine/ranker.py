import pandas as pd
import numpy as np


# ----------------------------
# HIGHER IS BETTER
# ----------------------------
def score_high_is_better(df, col):
    if col not in df.columns:
        return pd.Series(0.5, index=df.index)

    s = pd.to_numeric(df[col], errors="coerce")

    if len(s) <= 1:
        return pd.Series(0.5, index=df.index)

    ranks = s.rank(method="average", ascending=False, na_option="bottom")
    n = len(s)

    if n <= 1:
        return pd.Series(0.5, index=df.index)

    return 1 - ((ranks - 1) / (n - 1))


# ----------------------------
# LOWER IS BETTER
# ----------------------------
def score_low_is_better(df, col):
    if col not in df.columns:
        return pd.Series(0.5, index=df.index)

    s = pd.to_numeric(df[col], errors="coerce")

    if len(s) <= 1:
        return pd.Series(0.5, index=df.index)

    ranks = s.rank(method="average", ascending=True, na_option="bottom")
    n = len(s)

    if n <= 1:
        return pd.Series(0.5, index=df.index)

    return 1 - ((ranks - 1) / (n - 1))


# ----------------------------
# SAFE FALLBACK
# ----------------------------
def safe(series):
    return series.fillna(0.5)


# ----------------------------
# GROUP AVERAGING
# ----------------------------
def avg_score(*series_list):
    df = pd.concat(series_list, axis=1)
    return df.mean(axis=1)