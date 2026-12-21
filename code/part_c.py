import os
import sys

sys.path.insert(0, ".")
sys.path.insert(0, "code")

import numpy as np
import pandas as pd
from part_a import clean_orders
from helpers import fmt, ols_report


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    _, clean_df, _ = clean_orders()
    df = clean_df.copy()

    # 1. Correlation check (multicollinearity)
    corr_cols = ["items", "distance_km", "fruits_veg", "evening_peak", "riders_per_open_order"]
    corr_matrix = df[corr_cols].corr()
    r_peak_riders = float(corr_matrix.loc["evening_peak", "riders_per_open_order"])
    collinear_flag = bool(abs(r_peak_riders) > 0.70)

    y = df["delivery_min"]

    # 2. Full OLS model (with riders_per_open_order)
    X_full = df[["items", "distance_km", "fruits_veg", "evening_peak", "riders_per_open_order"]]
    full_table, full_r2, full_n = ols_report(X_full, y)

    # 3. Final OLS model (dropping riders_per_open_order)
    final_features = ["items", "distance_km", "fruits_veg", "evening_peak"]
    X_final = df[final_features]
    final_table, final_r2, final_n = ols_report(X_final, y)
    final_table.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")

    # 4. Residual check by cluster (actual - predicted)
    A = np.column_stack([np.ones(len(X_final)), X_final.to_numpy(dtype=float)])
    beta = final_table["coef"].to_numpy(dtype=float)
    df["predicted_min"] = A @ beta
    df["residual_min"] = df["delivery_min"] - df["predicted_min"]

    resid_by_cluster = pd.DataFrame(
        {
            "orders": df.groupby("cluster")["residual_min"].count(),
            "mean_actual_min": df.groupby("cluster")["delivery_min"].mean(),
            "mean_predicted_min": df.groupby("cluster")["predicted_min"].mean(),
            "mean_residual_min": df.groupby("cluster")["residual_min"].mean(),
        }
    ).sort_values(by="mean_residual_min", ascending=False)
    resid_by_cluster.to_csv(
        "outputs/part_c_residual_by_cluster.csv", index_label="cluster", float_format="%.4f"
    )

    # 5. Size 3 candidate operational fixes in minutes saved (using final OLS coefficients)
    coef = final_table["coef"]
    evening_orders = int(df["evening_peak"].sum())
    fv_orders = int(df["fruits_veg"].sum())
    all_orders = int(len(df))

    # Fix 1: Cut evening_peak penalty by 50% (rider surge staffing in 19:00-22:59)
    fix1_per_order = float(coef["evening_peak"] * 0.50)
    fix1_total_min = float(fix1_per_order * evening_orders)

    # Fix 2: Cut Fruits & Vegetables pick penalty by 50% (pre-staging / dedicated picker)
    fix2_per_order = float(coef["fruits_veg"] * 0.50)
    fix2_total_min = float(fix2_per_order * fv_orders)

    # Fix 3: Trim average delivery distance by 0.2 km (re-zoning / micro-fulfillment routing)
    fix3_per_order = float(coef["distance_km"] * 0.20)
    fix3_total_min = float(fix3_per_order * all_orders)

    results = {
        "corr_evening_peak_riders": r_peak_riders,
        "collinear_flag_070": collinear_flag,
        "full_model_n": int(full_n),
        "full_model_r2": float(full_r2),
        "full_coef_evening_peak": float(full_table.loc["evening_peak", "coef"]),
        "full_coef_riders_per_open_order": float(full_table.loc["riders_per_open_order", "coef"]),
        "final_model_n": int(final_n),
        "final_model_r2": float(final_r2),
        "final_coef_intercept": float(coef["intercept"]),
        "final_coef_items": float(coef["items"]),
        "final_coef_distance_km": float(coef["distance_km"]),
        "final_coef_fruits_veg": float(coef["fruits_veg"]),
        "final_coef_evening_peak": float(coef["evening_peak"]),
        "worst_residual_cluster": str(resid_by_cluster.index[0]),
        "worst_residual_min": float(resid_by_cluster.iloc[0]["mean_residual_min"]),
        "best_residual_cluster": str(resid_by_cluster.index[-1]),
        "best_residual_min": float(resid_by_cluster.iloc[-1]["mean_residual_min"]),
        "fix1_evening_50pct_min_per_order": fix1_per_order,
        "fix1_evening_50pct_total_min": fix1_total_min,
        "fix2_fv_50pct_min_per_order": fix2_per_order,
        "fix2_fv_50pct_total_min": fix2_total_min,
        "fix3_dist_02km_min_per_order": fix3_per_order,
        "fix3_dist_02km_total_min": fix3_total_min,
    }

    with open("outputs/part_c_results.txt", "w", newline="\n") as f:
        for k, v in results.items():
            f.write(f"{k} = {fmt(v)}\n")
