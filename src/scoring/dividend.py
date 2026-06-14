# src/scoring/dividend.py

from src.engine.ranker import (
    score_high_is_better,
    score_low_is_better,
    avg_score
)


def dividend_score(df):

    # ----------------------------
    # COMPONENT 1: ENTRY VALUE
    # ----------------------------
    discount = score_high_is_better(df, "52W Discount") * 0.15

    # ----------------------------
    # COMPONENT 2: PAYOUT QUALITY
    # (lower is better)
    # ----------------------------
    payout = score_low_is_better(df, "Payout Ratio")
    fcf_payout = score_low_is_better(df, "FCF Payout Ratio")
    payout_block = avg_score(payout, fcf_payout) * 0.25

    # ----------------------------
    # COMPONENT 3: DIVIDEND GROWTH ENGINE
    # ----------------------------
    d3 = score_high_is_better(df, "Div 3Y")
    d5 = score_high_is_better(df, "Div 5Y")
    d10 = score_high_is_better(df, "Div 10Y")
    streak = score_high_is_better(df, "Dividend Streak")

    growth_block = avg_score(d3, d5, d10, streak) * 0.4

    # ----------------------------
    # COMPONENT 4: SAFETY
    # ----------------------------
    coverage = score_high_is_better(df, "Interest Coverage") * 0.2

    # ----------------------------
    # FINAL SCORE
    # ----------------------------
    return discount + payout_block + growth_block + coverage