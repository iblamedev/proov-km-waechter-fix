# Summary: km_since_service, avg_daily_km, and load_factor separate cars that broke down from those that did not.
# Total odometer_km and age_years are nearly identical across both groups and do not predict breakdowns.

import pandas as pd


def normalize(series: pd.Series) -> pd.Series:
    """Min-max normalize a numeric series to [0, 1]."""
    span = series.max() - series.min()
    if span == 0:
        return pd.Series(0.0, index=series.index)
    return (series - series.min()) / span


def main() -> None:
    df = pd.read_csv("fleet_history.csv")

    numeric_cols = [c for c in df.select_dtypes(include="number").columns if c != "broke_down"]
    print("Group means (broke_down=0 vs broke_down=1):")
    print(df.groupby("broke_down")[numeric_cols].mean().round(2))
    print()

    # Risk score (0-100) using the three factors that actually separate breakdowns.
    score = (
        0.40 * normalize(df["km_since_service"])
        + 0.35 * normalize(df["avg_daily_km"])
        + 0.25 * normalize(df["load_factor"])
    ) * 100
    df["risk_score"] = score.round(1)

    ranked = df.sort_values("risk_score", ascending=False)
    print("Top 15 highest-risk cars:")
    print(ranked[["car_id", "km_since_service", "avg_daily_km", "load_factor", "broke_down", "risk_score"]].head(15).to_string(index=False))


if __name__ == "__main__":
    main()
