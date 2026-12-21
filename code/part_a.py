import os
import sys

sys.path.insert(0, ".")

import pandas as pd
from helpers import count_distinct, drop_exact_duplicates, fmt, load_csv

CLUSTER_MAP = {
    "andheri": "Andheri",
    "andheri w": "Andheri",
    "powai": "Powai",
    "thane": "Thane",
    "koramangala": "Koramangala",
    "kormangala": "Koramangala",
    "whitefield": "Whitefield",
    "white field": "Whitefield",
    "hsr": "HSR Layout",
    "hsr layout": "HSR Layout",
}


def standardize_cluster(val):
    if pd.isna(val):
        return val
    key = str(val).strip().lower()
    return CLUSTER_MAP.get(key, str(val).strip())


def standardize_category(val):
    if pd.isna(val):
        return val
    text = str(val).strip().lower().replace(" and ", " & ")
    return text.title()


def extract_hour(ts_val):
    return int(str(ts_val)[11:13])


def map_band(hour):
    if 6 <= hour <= 10:
        return "Morning"
    if 11 <= hour <= 14:
        return "Lunch"
    if 15 <= hour <= 18:
        return "Afternoon"
    return "Evening"


def clean_orders(raw_path="data/orders_raw.csv"):
    raw_df = load_csv(raw_path)
    raw_rows = int(len(raw_df))

    dedup_df = drop_exact_duplicates(raw_df).copy()
    rows_after_dedupe = int(len(dedup_df))
    duplicate_rows = int(raw_rows - rows_after_dedupe)

    blank_delivery_min = int(dedup_df["delivery_min"].isna().sum())
    impossible_delivery = int((dedup_df["delivery_min"] > 90).sum())
    impossible_distance = int((dedup_df["distance_km"] > 10).sum())
    distinct_cluster_spellings_before = count_distinct(dedup_df["cluster"])
    distinct_category_spellings_before = count_distinct(dedup_df["category"])

    valid_delivery_mask = dedup_df["delivery_min"].notna() & (dedup_df["delivery_min"] <= 90)
    valid_distance_mask = dedup_df["distance_km"].notna() & (dedup_df["distance_km"] <= 10)
    median_valid_delivery = float(dedup_df.loc[valid_delivery_mask, "delivery_min"].median())
    median_valid_distance = float(dedup_df.loc[valid_distance_mask, "distance_km"].median())

    dedup_df["cluster"] = dedup_df["cluster"].map(standardize_cluster)
    dedup_df["category"] = dedup_df["category"].map(standardize_category)
    distinct_cluster_after = count_distinct(dedup_df["cluster"])
    distinct_category_after = count_distinct(dedup_df["category"])

    dedup_df.loc[dedup_df["delivery_min"] > 90, "delivery_min"] = median_valid_delivery
    dedup_df.loc[dedup_df["distance_km"] > 10, "distance_km"] = median_valid_distance

    clean_df = dedup_df.dropna(subset=["delivery_min"]).copy()
    rows_clean = int(len(clean_df))

    clean_df["order_date"] = pd.to_datetime(clean_df["order_ts"]).dt.normalize()
    clean_df["order_hour"] = clean_df["order_ts"].map(extract_hour)
    clean_df["band"] = clean_df["order_hour"].map(map_band)
    clean_df["on_time"] = (clean_df["delivery_min"] <= 10).astype(int)
    clean_df["on_time_strict"] = (clean_df["delivery_min"] < 10).astype(int)
    clean_df["fruits_veg"] = (clean_df["category"] == "Fruits & Vegetables").astype(int)
    clean_df["evening_peak"] = (clean_df["band"] == "Evening").astype(int)

    metrics = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_delivery_min": blank_delivery_min,
        "impossible_delivery": impossible_delivery,
        "impossible_distance": impossible_distance,
        "distinct_cluster_spellings_before": distinct_cluster_spellings_before,
        "distinct_category_spellings_before": distinct_category_spellings_before,
        "distinct_cluster_after": distinct_cluster_after,
        "distinct_category_after": distinct_category_after,
        "median_valid_delivery": median_valid_delivery,
        "median_valid_distance": median_valid_distance,
        "rows_clean": rows_clean,
        "distinct_order_dates": count_distinct(clean_df["order_date"]),
        "orders_mumbai": int((clean_df["city"] == "Mumbai").sum()),
        "orders_bengaluru": int((clean_df["city"] == "Bengaluru").sum()),
        "on_time_pct": float(clean_df["on_time"].mean() * 100.0),
        "on_time_pct_strict": float(clean_df["on_time_strict"].mean() * 100.0),
        "mean_delivery_min": float(clean_df["delivery_min"].mean()),
        "median_delivery_min": float(clean_df["delivery_min"].median()),
        "fruits_veg_orders": int(clean_df["fruits_veg"].sum()),
        "evening_peak_orders": int(clean_df["evening_peak"].sum()),
    }
    return raw_df, clean_df, metrics


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    raw_df, clean_df, metrics = clean_orders()

    fingerprint_lines = [
        f"orders_raw.csv rows = {int(len(raw_df))}",
        f"sum of items = {int(raw_df['items'].sum())}",
        f"sum of store_id = {int(raw_df['store_id'].sum())}",
    ]
    with open("outputs/fingerprint.txt", "w", newline="\n") as f:
        f.write("\n".join(fingerprint_lines) + "\n")

    ordered_keys = [
        "raw_rows",
        "duplicate_rows",
        "rows_after_dedupe",
        "blank_delivery_min",
        "impossible_delivery",
        "impossible_distance",
        "distinct_cluster_spellings_before",
        "distinct_category_spellings_before",
        "distinct_cluster_after",
        "distinct_category_after",
        "median_valid_delivery",
        "median_valid_distance",
        "rows_clean",
        "distinct_order_dates",
        "orders_mumbai",
        "orders_bengaluru",
        "on_time_pct",
        "on_time_pct_strict",
        "mean_delivery_min",
        "median_delivery_min",
        "fruits_veg_orders",
        "evening_peak_orders",
    ]
    with open("outputs/part_a_results.txt", "w", newline="\n") as f:
        for k in ordered_keys:
            f.write(f"{k} = {fmt(metrics[k])}\n")
