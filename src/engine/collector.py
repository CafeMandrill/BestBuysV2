class DataCollector:
    def __init__(self, fmp, yahoo):
        self.fmp = fmp
        self.yahoo = yahoo

    def fetch(self, ticker):
        quote = self.fmp.quote(ticker)
        key = self.fmp.key_metrics(ticker)
        fin = self.fmp.financials(ticker)
        cf = self.fmp.cashflow(ticker)

        hist = self.yahoo.history(ticker, "10y")
        div = self.yahoo.dividends(ticker)

        return quote, key, fin, cf, hist, div