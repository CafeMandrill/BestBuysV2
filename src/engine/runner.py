import os
import pandas as pd
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

from src.data.fmp_client import FMPClient
from src.data.yahoo_client import YahooClient

# Feature calculations
from src.features.price_metrics import (
    calc_52w_high_discount,
    calc_52w_low_premium,
    fcf_yield,
)
from src.features.balance_sheet_metrics import (
    net_cash, net_cash_pct, interest_coverage, fcf_margin
)
from src.features.metrics import (
    price_growth, dividend_cagr, dividend_streak
)
from src.features.dividend_metrics import fcf_payout, chowder_rule   # added

# Scoring
from src.scoring.dividend import dividend_score
from src.scoring.fundamentals import fundamental_score
from src.scoring.totalgrowth import total_score

# Utils
from src.engine.debug import debug_missing_metrics
from config.watchlist import WATCHLIST


FMP_KEY = os.getenv("FMP_API_KEY")
if not FMP_KEY:
    raise ValueError("FMP_API_KEY not found in environment variables!")

fmp = FMPClient(FMP_KEY)
yahoo = YahooClient()

DEBUG = True


def process(ticker):
    """Fetch all data and compute metrics for one ticker"""
    try:
        snap = fmp.full_snapshot(ticker)
        profile = fmp.profile(ticker) or {}

        quote = snap.get("quote") or {}
        key = snap.get("key") or {}
        fin = snap.get("fin") or {}
        cf = snap.get("cf") or {}

        hist = yahoo.history(ticker, "10y")
        div = yahoo.dividends(ticker)

        # === Dividend Data Processing ===
        if div is not None and not div.empty:
            annual_div = div.resample("YE").sum()
            latest_annual_div_paid = annual_div.iloc[-1] if not annual_div.empty else None
            
            net_income = fin.get("netIncome") or fin.get("netIncomeTTM") or None
            payout_ratio = (latest_annual_div_paid / net_income 
                          if latest_annual_div_paid and net_income and net_income != 0 else None)
        else:
            latest_annual_div_paid = None
            payout_ratio = None

        # Basic data
        price = quote.get("price")
        market_cap = quote.get("marketCap")
        high_52w = quote.get("yearHigh")
        low_52w = quote.get("yearLow")
        div_yield = quote.get("dividendYield")

        revenue = fin.get("revenue")
        ebit = fin.get("ebitda") or fin.get("ebit")
        debt = key.get("totalDebt")
        cash = key.get("cashAndCashEquivalents")
        fcf = cf.get("freeCashFlow")
        interest = key.get("interestExpense")

        # === Computed Metrics ===
        price_5y = price_growth(hist, 5) if hist is not None and not getattr(hist, 'empty', True) else None
        price_10y = price_growth(hist, 10) if hist is not None and not getattr(hist, 'empty', True) else None

        div_3y = dividend_cagr(div, 3)
        div_5y = dividend_cagr(div, 5)
        div_10y = dividend_cagr(div, 10)
        streak = dividend_streak(div)
        chowder = chowder_rule(div_yield, div_5y)

        row = {
            "Ticker": ticker,
            "Name": profile.get("companyName"),
            "Price": price,
            "Market Cap": market_cap,
            "Div Yield": div_yield,
            "Dividends Paid (Annual)": latest_annual_div_paid,
            "Payout Ratio": payout_ratio,
            "FCF Payout Ratio": fcf_payout(latest_annual_div_paid, fcf),
            "Chowder Rule": chowder,

            # Price
            "52W High": high_52w,
            "52W Low": low_52w,
            "52W Discount": calc_52w_high_discount(price, high_52w),
            "52W Low Premium": calc_52w_low_premium(price, low_52w),
            "FCF Yield": fcf_yield(fcf, market_cap),
            "Price 5Y": price_5y,
            "Price 10Y": price_10y,

            # Balance Sheet
            "Net Cash": net_cash(cash, debt),
            "Net Cash %": net_cash_pct(cash, debt, market_cap),

            # Profitability & Safety
            "Interest Coverage": interest_coverage(ebit, interest),
            "FCF Margin": fcf_margin(fcf, revenue),

            # Core Values
            "Revenue": revenue,
            "EBIT": ebit,
            "Debt": debt,
            "Cash": cash,
            "FCF": fcf,

            # Dividend Growth
            "Div 3Y": div_3y,
            "Div 5Y": div_5y,
            "Div 10Y": div_10y,
            "Dividend Streak": streak,
        }

        return row

    except Exception as e:
        print(f"❌ Error processing {ticker}: {e}")
        return {"Ticker": ticker}


def compute_composite_score(df: pd.DataFrame, previous_df=None) -> pd.DataFrame:
    df = df.copy()

    df["DG Score"] = dividend_score(df)
    df["FG Score"] = fundamental_score(df)
    df["TG Score"] = total_score(df)

    df["Rank"] = df["TG Score"].rank(ascending=False).astype(int)
    df = df.sort_values("TG Score", ascending=False).reset_index(drop=True)

    # === NEW: Change Detection ===
    alerts = []
    if previous_df is not None:
        prev_top = set(previous_df.head(5)["Ticker"])
        curr_top = set(df.head(5)["Ticker"])

        new_entries = curr_top - prev_top
        if new_entries:
            for ticker in new_entries:
                row = df[df["Ticker"] == ticker].iloc[0]
                alerts.append(f"🚨 <b>{ticker}</b> ({row['Name']}) jumped into **Top 5**!")
                alerts.append(f"TG Rank: #{row['Rank']} | TG Score: {row['TG Score']:.4f}")
                alerts.append("---")

    return df, alerts


def run():
    print("🚀 Starting stock ranking...")

    # Load previous results for comparison (if exists)
    previous_path = "output/latest_ranking.csv"
    previous_df = pd.read_csv(previous_path) if os.path.exists(previous_path) else None

    results = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futures = {ex.submit(process, t): t for t in WATCHLIST}
        for future in as_completed(futures):
            results.append(future.result())

    df = pd.DataFrame(results)

    if DEBUG:
        debug_missing_metrics(df)

    df_scored, alerts = compute_composite_score(df, previous_df)

    # Save outputs
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    df_scored.to_csv(f"output/ranking_{timestamp}.csv", index=False)
    df_scored.to_csv("output/latest_ranking.csv", index=False)   # for next comparison

    # === Send Alert if big movers ===
    if alerts:
        subject = f"Stock Ranking Alert - {len(alerts)//2} New Top 5 Entrants"
        body = f"<h2>Stock Ranking Update - {datetime.now().strftime('%Y-%m-%d %H:%M')}</h2><p>{'<br>'.join(alerts)}</p>"
        body += "<p>Full ranking attached in the latest CSV.</p>"
        send_email(subject, body)

    # Console output
    print(f"\n✅ Ranking complete! Saved to output/")
    print("\n🏆 Top 15 Best Bang-for-Buck:")
    print(df_scored[["Rank", "Ticker", "Name", "TG Score", "DG Score", "FG Score", 
                     "Div Yield", "FCF Yield", "52W Discount"]].head(15).round(4))

    return df_scored