# KPI Tree — Blinkit 10-Minute Delivery SLA

- **North Star Metric:** `on_time_pct` (share of clean orders with `delivery_min <= 10`) = **77.9025%** — Owner: **Regional Operations Director**
  - **Influencing Metrics (Operational Levers)**
    - Evening peak order share: `evening_peak_orders / rows_clean` = `2757 / 8734` = **0.3157** (31.57%) — Owner: **Fleet & Dispatch Lead**. A higher share of orders arriving during `19:00–22:59` increases rider queue congestion and lowers `on_time_pct`.
    - Fresh produce order share: `fruits_veg_orders / rows_clean` = `1891 / 8734` = **0.2165** (21.65%) — Owner: **Dark-Store Picking Lead**. Extra picking and weighing time for `Fruits & Vegetables` extends fulfillment and reduces `on_time_pct`.
    - Mean delivery time: `mean_delivery_min` = **8.7362** minutes — Owner: **Last-Mile Operations Manager**. Higher average fulfillment duration directly pushes more orders past the 10-minute SLA threshold.
    - Daily order volume: `rows_clean / distinct_order_dates` = `8734 / 28` = **311.9286** orders/day — Owner: **Growth & Demand Ops Lead**. Higher daily order throughput strains dark-store packing capacity and rider availability, pressuring `on_time_pct`.
  - **Guardrail Metrics (Must Not Degrade)**
    - Strict on-time rate: `on_time_pct_strict` (`delivery_min < 10`) = **65.0905%** — Owner: **SLA Quality Assurance Lead**. Pushing `<= 10` compliance can bunch deliveries right on the 10-minute boundary instead of speeding up actual fulfillment.
    - Median delivery time: `median_delivery_min` = **9.0000** minutes — Owner: **Network Performance Lead**. Teams could prioritize easy or short orders to lift `on_time_pct` while letting tail deliveries worsen.
    - Blank delivery-time share: `blank_delivery_min / rows_after_dedupe` = `266 / 9000` = **0.0296** (2.96%) — Owner: **Data Engineering Lead**. Unlogged or dropped slow deliveries would artificially inflate reported `on_time_pct`.

## Analytical Scope
This KPI tree is **descriptive** (summarizing what happened across the four-week cleaned extract and assigning ownership), while Part C adds **explanatory and prescriptive** analysis by quantifying which operational drivers move `delivery_min` and ranking candidate fixes by minutes saved.
