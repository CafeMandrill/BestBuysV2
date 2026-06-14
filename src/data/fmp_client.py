# src/data/fmp_client.py

import requests
from src.data.cache.cache_manager import get_cache, set_cache

BASE = "https://financialmodelingprep.com/api/v3"


class FMPClient:
    def __init__(self, api_key: str):
        self.api_key = api_key

    def _get(self, url, params=None):
        if params is None:
            params = {}

        params["apikey"] = self.api_key
        return requests.get(url, params=params, timeout=15).json()

    # ---------------------------
    # CORE SNAPSHOT DATA
    # ---------------------------
    def profile(self, ticker):
        key = f"fmp_profile_{ticker}"
        cached = get_cache(key)
        if cached:
            return cached
        url = f"{BASE}/profile/{ticker}"
        data = self._get(url)
        result = data[0] if data else None
        set_cache(key, result)
        return result
    
    def quote(self, ticker):
        key = f"fmp_quote_{ticker}"
        cached = get_cache(key)
        if cached:
            return cached

        url = f"{BASE}/quote/{ticker}"
        data = self._get(url)

        result = data[0] if isinstance(data, list) and data else None
        set_cache(key, result)
        return result

    def key_metrics(self, ticker):
        key = f"fmp_key_{ticker}"
        cached = get_cache(key)
        if cached:
            return cached

        url = f"{BASE}/key-metrics/{ticker}"
        data = self._get(url)

        result = data[0] if data else None
        set_cache(key, result)
        return result

    def financials(self, ticker):
        key = f"fmp_fin_{ticker}"
        cached = get_cache(key)
        if cached:
            return cached

        url = f"{BASE}/income-statement/{ticker}?limit=1"
        data = self._get(url)

        result = data[0] if data else None
        set_cache(key, result)
        return result

    def cashflow(self, ticker):
        key = f"fmp_cf_{ticker}"
        cached = get_cache(key)
        if cached:
            return cached

        url = f"{BASE}/cash-flow-statement/{ticker}?limit=1"
        data = self._get(url)

        result = data[0] if data else None
        set_cache(key, result)
        return result
    
    def income_statement(self, ticker):
        """More complete income statement"""
        key = f"fmp_income_{ticker}"
        cached = get_cache(key)
        if cached:
            return cached

        url = f"{BASE}/income-statement/{ticker}?limit=1"
        data = self._get(url)
        result = data[0] if data else None
        set_cache(key, result)
        return result
    def full_snapshot(self, ticker):
        quote = self.quote(ticker)
        key = self.key_metrics(ticker)
        fin = self.income_statement(ticker)   # changed
        cf = self.cashflow(ticker)

        return {
            "quote": quote,
            "key": key,
            "fin": fin,
            "cf": cf
        }