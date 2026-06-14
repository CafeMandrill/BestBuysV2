# src/data/yahoo_client.py

import yfinance as yf
from src.data.cache.cache_manager import get_cache, set_cache


class YahooClient:

    def history(self, ticker, period="10y"):
        key = f"yahoo_hist_{ticker}_{period}"
        cached = get_cache(key)
        if cached:
            return cached

        t = yf.Ticker(ticker)
        df = t.history(period=period)

        set_cache(key, df)
        return df

    def dividends(self, ticker):
        key = f"yahoo_div_{ticker}"
        cached = get_cache(key)
        if cached:
            return cached

        t = yf.Ticker(ticker)
        div = t.dividends

        set_cache(key, div)
        return div

    def income(self, ticker):
        key = f"yahoo_income_{ticker}"
        cached = get_cache(key)
        if cached:
            return cached

        t = yf.Ticker(ticker)
        df = t.get_income_stmt(freq="yearly")

        set_cache(key, df)
        return df