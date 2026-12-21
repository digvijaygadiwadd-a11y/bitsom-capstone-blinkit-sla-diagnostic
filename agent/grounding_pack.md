# Grounding Pack — Verified Outputs Only

All values come directly from `outputs/fingerprint.txt`, `outputs/part_a_results.txt`, `outputs/part_b_results.txt`, `outputs/part_c_results.txt`, `outputs/part_c_regression.csv`, and `outputs/part_c_residual_by_cluster.csv`.

## Fingerprint & Data Quality (Part A)
- `orders_raw.csv rows = 9060`, `sum of items = 37016`, `sum of store_id = 59229`
- `duplicate_rows = 60` -> `rows_after_dedupe = 9000`
- `blank_delivery_min = 266` (dropped; share = `266 / 9000 = 0.0296`)
- `impossible_delivery = 23` (`> 90`, replaced by `median_valid_delivery = 9.0000`)
- `impossible_distance = 42` (`> 10`, replaced by `median_valid_distance = 1.8000`)
- `distinct_cluster_spellings_before = 17` -> `6`; `distinct_category_spellings_before = 10` -> `5`
- `rows_clean = 8734` (`distinct_order_dates = 28`, `orders_mumbai = 4349`, `orders_bengaluru = 4385`)
- `on_time_pct` (`<= 10 min`) = `77.9025%`; `on_time_pct_strict` (`< 10 min`) = `65.0905%`
- `mean_delivery_min = 8.7362`; `median_delivery_min = 9.0000`
- `fruits_veg_orders = 1891`; `evening_peak_orders = 2757`

## Bottlenecks & Welch t-Tests (Part B, `alpha = 0.05`)
- `cells_with_150_or_more = 24`
- `bottleneck_1 = Andheri | Evening` (`8.2627%`)
- `bottleneck_2 = Koramangala | Evening` (`30.5785%`)
- `bottleneck_3 = Whitefield | Lunch` (`51.4986%`)
- `fourth_lowest_cell = Powai | Evening` (`70.1717%`)
- `bottleneck_orders = 1323`
- `lowest_band = Evening` (`54.2256%`); `lowest_category = Fruits & Vegetables` (`62.8239%`); `lowest_cluster = Andheri` (`64.9351%`)
- Test 1 (rest vs top-3 bottlenecks, H1: `mean_a < mean_b`): `mean_a = 8.1374`, `mean_b = 12.0907`, `t = -52.8482`, `df = 1676.2445`, `p = 0.0000`, `reject_h0 = yes` (post-hoc selection bias caveat applies).
- Test 2 (`Thane` vs `Powai`, H1: `mean_a < mean_b`): `mean_a = 8.2602`, `mean_b = 8.3104`, `t = -0.6139`, `df = 2882.7790`, `p = 0.2697`, `reject_h0 = no` (not proof of equality; Type II error risk).

## OLS Regression, Residuals & Fix Sizing (Part C)
- Multicollinearity: `corr_evening_peak_riders = -0.9607` (`collinear_flag_070 = yes`).
- Full OLS (`n = 8734`, `r2 = 0.6792`): `evening_peak = 2.7852`, `riders_per_open_order = 0.2662` (sign distorted by overlap).
- Final OLS (`n = 8734`, `r2 = 0.6790`, all `p_value = 0.0000`): `intercept = 2.4396`, `items = 0.3472`, `distance_km = 2.0674`, `fruits_veg = 1.5656`, `evening_peak = 2.5454`.
- Cluster residuals (`actual - predicted`):
  - `Andheri`: `1463` orders, actual `9.6446`, predicted `8.7101`, residual `0.9345`
  - `Koramangala`: `1482` orders, actual `9.0607`, predicted `8.7462`, residual `0.3145`
  - `Whitefield`: `1447` orders, actual `8.8487`, predicted `8.6592`, residual `0.1895`
  - `Powai`: `1437` orders, actual `8.3104`, predicted `8.7761`, residual `-0.4657`
  - `HSR Layout`: `1456` orders, actual `8.2754`, predicted `8.7670`, residual `-0.4916`
  - `Thane`: `1449` orders, actual `8.2602`, predicted `8.7588`, residual `-0.4986`
- Fix sizing (minutes saved):
  - Fix 3 (trim `distance_km` by `0.2 km`, `8734` orders): `0.4135` min/order, `3611.4015` total min
  - Fix 1 (cut `evening_peak` penalty by `50%`, `2757` orders): `1.2727` min/order, `3508.8728` total min
  - Fix 2 (cut `fruits_veg` penalty by `50%`, `1891` orders): `0.7828` min/order, `1480.2562` total min
- Note: All budgets and rider cost metrics are tracked in **INR**.
