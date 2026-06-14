# src/scoring/total.py

from src.engine.ranker import (
    score_high_is_better,
    score_low_is_better,
    avg_score
)


def total_score(df):

    discount = score_high_is_better(df, "52W Discount") * 0.15

    payout = score_low_is_better(df, "Payout Ratio")
    fcf_payout = score_low_is_better(df, "FCF Payout Ratio")
    payout_block = avg_score(payout, fcf_payout) * 0.125

    d3 = score_high_is_better(df, "Div 3Y")
    d5 = score_high_is_better(df, "Div 5Y")
    d10 = score_high_is_better(df, "Div 10Y")
    streak = score_high_is_better(df, "Dividend Streak")
    growth_block = avg_score(d3, d5, d10, streak) * 0.2

    coverage = score_high_is_better(df, "Interest Coverage") * 0.1

    net_cash = score_high_is_better(df, "Net Cash")
    net_cash_pct = score_high_is_better(df, "Net Cash %")
    liquidity = avg_score(net_cash, net_cash_pct) * 0.125

    fcf_margin = score_high_is_better(df, "FCF Margin") * 0.1

    fcf = score_high_is_better(df, "FCF")
    p5 = score_high_is_better(df, "Price 5Y")
    p10 = score_high_is_better(df, "Price 10Y")
    growth = avg_score(fcf, p5, p10) * 0.2

    return (
        discount
        + payout_block
        + growth_block
        + coverage
        + liquidity
        + fcf_margin
        + growth
    )