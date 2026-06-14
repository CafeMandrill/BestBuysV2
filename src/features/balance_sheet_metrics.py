def net_cash(cash, debt):
    if cash is None or debt is None:
        return None
    return cash - debt


def net_cash_pct(cash, debt, market_cap):
    if not cash or not debt or not market_cap:
        return None
    return (cash - debt) / market_cap


def interest_coverage(ebit, interest_expense):
    if not ebit or not interest_expense:
        return None
    return ebit / interest_expense


def fcf_margin(fcf, revenue):
    if not fcf or not revenue:
        return None
    return fcf / revenue