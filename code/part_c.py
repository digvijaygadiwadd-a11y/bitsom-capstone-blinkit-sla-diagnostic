import os
import sys

sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd
from part_a import clean_orders
from helpers import fmt, ols_report

FULL = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
FINAL = ["items", "distance_km", "evening_peak", "fruits_veg"]

if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    _, df, _ = clean_orders()
    y = df["delivery_min"]

    corr = df[FULL].corr()
    full, full_r2, _ = ols_report(df[FULL], y)
    final, r2, n = ols_report(df[FINAL], y)
    final.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")
    coef = final["coef"]

    fixes = {
        "evening_peak_capacity": coef["evening_peak"] * int(df["evening_peak"].sum()),
        "fruits_veg_picking": coef["fruits_veg"] * int(df["fruits_veg"].sum()),
        "shorter_radius_0_5km": coef["distance_km"] * 0.5 * n,
    }
    ranked = sorted(fixes.items(), key=lambda kv: kv[1], reverse=True)

    def predict(row):
        return coef["intercept"] + sum(coef[c] * row[c] for c in FINAL)

    df["residual"] = y - df.apply(predict, axis=1)
    resid = df.groupby("cluster")["residual"].mean().sort_values(ascending=False)
    resid.to_frame("residual").to_csv(
        "outputs/part_c_residual_by_cluster.csv", index_label="cluster", float_format="%.4f"
    )
    flagged = sorted(resid[resid > 0.5].index)

    results = {
        "corr_riders_evening_peak": corr.loc["riders_per_open_order", "evening_peak"],
        "corr_items_distance": corr.loc["items", "distance_km"],
        "full_model_r2": full_r2,
        "full_model_coef_evening_peak": full.loc["evening_peak", "coef"],
        "full_model_coef_riders": full.loc["riders_per_open_order", "coef"],
        "model_n": int(n),
        "model_r2": r2,
    }
    for term in ["intercept"] + FINAL:
        results[f"coef_{term}"] = final.loc[term, "coef"]
        results[f"p_{term}"] = final.loc[term, "p_value"]
    for i, (name, minutes) in enumerate(ranked, 1):
        results[f"fix_rank_{i}"] = name
        results[f"fix_rank_{i}_minutes_saved"] = minutes
    results["clusters_flagged_residual_gt_0_5"] = "; ".join(flagged) or "none"
    results["top_residual_cluster"] = resid.index[0]
    results["top_residual_cluster_mean"] = resid.iloc[0]

    with open("outputs/part_c_results.txt", "w", newline="\n") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")
