# Chart Specifications (Text-Only - No Images)

## Chart 1: Worst SLA Cells vs. Fourth-Lowest Benchmark
- **Type:** Horizontal bar chart sorted ascending by `on_time_pct` (`<= 10 min`).
- **X-axis:** `on_time_pct` (`0%` to `100%`), vertical dashed reference line at network average `77.9025%`.
- **Y-axis:** Top 3 bottleneck cells plus 4th-lowest cell (`outputs/part_b_results.txt`).
- **Message / Takeaway:** `Andheri | Evening` (`8.2627%`), `Koramangala | Evening` (`30.5785%`), and `Whitefield | Lunch` (`51.4986%`) sit far below the 4th-lowest cell (`Powai | Evening`, `70.1717%`).

| cell | on_time_pct | gap_vs_4th_cell_pp |
|---|---:|---:|
| Andheri \| Evening | 8.2627 | -61.9090 |
| Koramangala \| Evening | 30.5785 | -39.5932 |
| Whitefield \| Lunch | 51.4986 | -18.6731 |
| Powai \| Evening | 70.1717 | 0.0000 |

## Chart 2: Mean OLS Residual by Cluster (`actual - predicted`)
- **Type:** Diverging horizontal bar chart centered at `0.0000` minutes.
- **X-axis:** `mean_residual_min` (`-0.6000` to `+1.1000` minutes).
- **Y-axis:** All 6 clusters sorted descending by `mean_residual_min` (`outputs/part_c_residual_by_cluster.csv`).
- **Message / Takeaway:** Positive residuals pinpoint localized dark-store/queue delays (`Andheri` `+0.9345` min) not explained by global order attributes.

| cluster | orders | mean_actual_min | mean_predicted_min | mean_residual_min |
|---|---:|---:|---:|---:|
| Andheri | 1463 | 9.6446 | 8.7101 | 0.9345 |
| Koramangala | 1482 | 9.0607 | 8.7462 | 0.3145 |
| Whitefield | 1447 | 8.8487 | 8.6592 | 0.1895 |
| Powai | 1437 | 8.3104 | 8.7761 | -0.4657 |
| HSR Layout | 1456 | 8.2754 | 8.7670 | -0.4916 |
| Thane | 1449 | 8.2602 | 8.7588 | -0.4986 |

## Chart 3: Candidate Operational Fixes Ranked by Total Minutes Saved
- **Type:** Vertical bar chart ordered by total minutes saved, with per-order savings labeled above each bar.
- **X-axis:** Three sized fixes from `outputs/part_c_results.txt`.
- **Y-axis:** Total minutes saved (`0` to `4000` minutes).
- **Message / Takeaway:** Trimming distance by `0.2 km` saves the most total minutes (`3611.4015`), while halving the evening-peak penalty nearly ties it (`3508.8728`) with more than 3x the per-order impact (`1.2727` vs `0.4135` min/order).

| fix | orders_affected | min_saved_per_order | total_min_saved |
|---|---:|---:|---:|
| Fix 3: Trim distance by 0.2 km | 8734 | 0.4135 | 3611.4015 |
| Fix 1: Cut evening_peak penalty 50% | 2757 | 1.2727 | 3508.8728 |
| Fix 2: Cut fruits_veg penalty 50% | 1891 | 0.7828 | 1480.2562 |
