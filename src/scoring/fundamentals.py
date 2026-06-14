# src/scoring/fundamentals.py

from src.engine.ranker import (
    score_high_is_better,
    avg_score
)


def fundamental_score(df):

    discount = score_high_is_better(df, "52W Discount") * 0.15

    net_cash = score_high_is_better(df, "Net Cash")
    net_cash_pct = score_high_is_better(df, "Net Cash %")
    liquidity = avg_score(net_cash, net_cash_pct) * 0.25

    fcf_margin = score_high_is_better(df, "FCF Margin") * 0.2

    fcf = score_high_is_better(df, "FCF")
    p5 = score_high_is_better(df, "Price 5Y")
    p10 = score_high_is_better(df, "Price 10Y")

    growth = avg_score(fcf, p5, p10) * 0.4

    return discount + liquidity + fcf_margin + growth