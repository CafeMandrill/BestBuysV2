# src/scoring/sp500.py

from src.engine.ranker import percentile_rank, safe_score


def sp500_score(df):

    scores = []

    if "Div 3Y" in df:
        scores.append(percentile_rank(df, "Div 3Y"))

    if "Div 5Y" in df:
        scores.append(percentile_rank(df, "Div 5Y"))

    if "Div 10Y" in df:
        scores.append(percentile_rank(df, "Div 10Y"))

    if "Dividend Streak" in df:
        scores.append(percentile_rank(df, "Dividend Streak"))

    if "Price 5Y" in df:
        scores.append(percentile_rank(df, "Price 5Y"))

    if "Price 10Y" in df:
        scores.append(percentile_rank(df, "Price 10Y"))

    return safe_score(sum(scores) / len(scores))