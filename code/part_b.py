import os
import sys

sys.path.insert(0, ".")
sys.path.insert(0, "code")

import pandas as pd
from part_a import clean_orders
from helpers import fmt, welch_test


def summarize_by_key(df, key_col):
    orders = df.groupby(key_col)["delivery_min"].count()
    on_time_pct = df.groupby(key_col)["on_time"].mean() * 100.0
    mean_delivery_min = df.groupby(key_col)["delivery_min"].mean()
    out = pd.DataFrame(
        {
            "orders": orders,
            "on_time_pct": on_time_pct,
            "mean_delivery_min": mean_delivery_min,
        }
    )
    return out.sort_values(by="on_time_pct", ascending=True)


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    _, clean_df, _ = clean_orders()
    clean_df = clean_df.copy()
    clean_df["cell"] = clean_df["cluster"] + " | " + clean_df["band"]

    cell_all = summarize_by_key(clean_df, "cell")
    cell_table = cell_all[cell_all["orders"] >= 150].copy()
    band_table = summarize_by_key(clean_df, "band")
    category_table = summarize_by_key(clean_df, "category")
    cluster_table = summarize_by_key(clean_df, "cluster")

    cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")
    band_table.to_csv("outputs/part_b_band_table.csv", index_label="band", float_format="%.4f")
    category_table.to_csv("outputs/part_b_category_table.csv", index_label="category", float_format="%.4f")
    cluster_table.to_csv("outputs/part_b_cluster_table.csv", index_label="cluster", float_format="%.4f")

    top3_cells = list(cell_table.index[:3])
    fourth_cell = cell_table.index[3]
    bottleneck_mask = clean_df["cell"].isin(top3_cells)

    a1 = clean_df.loc[~bottleneck_mask, "delivery_min"]
    b1 = clean_df.loc[bottleneck_mask, "delivery_min"]
    t1_ma, t1_mb, t1_t, t1_df, t1_p = welch_test(a1, b1)

    a2 = clean_df.loc[clean_df["cluster"] == "Thane", "delivery_min"]
    b2 = clean_df.loc[clean_df["cluster"] == "Powai", "delivery_min"]
    t2_ma, t2_mb, t2_t, t2_df, t2_p = welch_test(a2, b2)

    results = {
        "cells_with_150_or_more": int(len(cell_table)),
        "bottleneck_1": top3_cells[0],
        "bottleneck_1_on_time_pct": float(cell_table.loc[top3_cells[0], "on_time_pct"]),
        "bottleneck_2": top3_cells[1],
        "bottleneck_2_on_time_pct": float(cell_table.loc[top3_cells[1], "on_time_pct"]),
        "bottleneck_3": top3_cells[2],
        "bottleneck_3_on_time_pct": float(cell_table.loc[top3_cells[2], "on_time_pct"]),
        "fourth_lowest_cell": fourth_cell,
        "fourth_lowest_on_time_pct": float(cell_table.loc[fourth_cell, "on_time_pct"]),
        "lowest_band": band_table.index[0],
        "lowest_band_on_time_pct": float(band_table.iloc[0]["on_time_pct"]),
        "lowest_category": category_table.index[0],
        "lowest_category_on_time_pct": float(category_table.iloc[0]["on_time_pct"]),
        "lowest_cluster": cluster_table.index[0],
        "lowest_cluster_on_time_pct": float(cluster_table.iloc[0]["on_time_pct"]),
        "bottleneck_orders": int(bottleneck_mask.sum()),
        "test1_mean_a": float(t1_ma),
        "test1_mean_b": float(t1_mb),
        "test1_t": float(t1_t),
        "test1_df": float(t1_df),
        "test1_p_one_tail": float(t1_p),
        "test1_reject_h0": bool(t1_p < 0.05),
        "test2_mean_a": float(t2_ma),
        "test2_mean_b": float(t2_mb),
        "test2_t": float(t2_t),
        "test2_df": float(t2_df),
        "test2_p_one_tail": float(t2_p),
        "test2_reject_h0": bool(t2_p < 0.05),
    }

    ordered_keys = [
        "cells_with_150_or_more",
        "bottleneck_1",
        "bottleneck_1_on_time_pct",
        "bottleneck_2",
        "bottleneck_2_on_time_pct",
        "bottleneck_3",
        "bottleneck_3_on_time_pct",
        "fourth_lowest_cell",
        "fourth_lowest_on_time_pct",
        "lowest_band",
        "lowest_band_on_time_pct",
        "lowest_category",
        "lowest_category_on_time_pct",
        "lowest_cluster",
        "lowest_cluster_on_time_pct",
        "bottleneck_orders",
        "test1_mean_a",
        "test1_mean_b",
        "test1_t",
        "test1_df",
        "test1_p_one_tail",
        "test1_reject_h0",
        "test2_mean_a",
        "test2_mean_b",
        "test2_t",
        "test2_df",
        "test2_p_one_tail",
        "test2_reject_h0",
    ]
    with open("outputs/part_b_results.txt", "w", newline="\n") as f:
        for k in ordered_keys:
            f.write(f"{k} = {fmt(results[k])}\n")
