def fcf_payout(dividends_paid, fcf):
    if not dividends_paid or not fcf or fcf <= 0:
        return None
    return dividends_paid / fcf


def chowder_rule(div_yield, div_cagr_5y):
    if div_yield is None or div_cagr_5y is None:
        return None
    return div_yield + div_cagr_5y