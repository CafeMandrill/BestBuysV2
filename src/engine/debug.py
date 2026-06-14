import pandas as pd


def debug_missing_metrics(df):

    missing_report = {}

    for col in df.columns:
        missing = df[col].isna().sum()
        pct = missing / len(df)

        if pct > 0:
            missing_report[col] = {
                "missing": missing,
                "pct": round(pct * 100, 2)
            }

    print("\n📊 MISSING METRICS REPORT")
    print("-" * 40)

    for k, v in sorted(missing_report.items(), key=lambda x: x[1]["pct"], reverse=True):
        print(f"{k}: {v['pct']}% missing ({v['missing']})")