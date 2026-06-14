import numpy as np


# ----------------------------
# 52 WEEK DISCOUNT
# ----------------------------
def calc_52w_high_discount(price, high_52w):
    if not price or not high_52w:
        return None
    return (high_52w - price) / high_52w


# ----------------------------
# NET CASH
# ----------------------------
def net_cash(cash, debt):
    if cash is None or debt is None:
        return None
    return cash - debt


def net_cash_pct(cash, debt, market_cap):
    if not cash or not debt or not market_cap:
        return None
    return (cash - debt) / market_cap


# ----------------------------
# PAYOUT RATIOS
# ----------------------------
def fcf_payout(dividends_paid, fcf):
    if not dividends_paid or not fcf:
        return None
    return dividends_paid / fcf


# ----------------------------
# INTEREST COVERAGE
# ----------------------------
def interest_coverage(ebit, interest_expense, ebitda=None):
    if interest_expense in [None, 0]:
        return None

    if ebit:
        return ebit / interest_expense
    if ebitda:
        return ebitda / interest_expense

    return None