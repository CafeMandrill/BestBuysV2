import numpy as np


def calc_52w_high_discount(price, high):
    if not price or not high:
        return None
    return 1 - (price / high)


def calc_52w_low_premium(price, low):
    if not price or not low:
        return None
    return (price / low) - 1


def fcf_yield(fcf, market_cap):
    if not fcf or not market_cap:
        return None
    return fcf / market_cap


def price_growth(current, past):
    if not current or not past:
        return None
    return (current - past) / past * 100