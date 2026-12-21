# Executive Memo - Blinkit 10-Minute Delivery SLA Diagnostic

**To:** Regional Operations Director  
**From:** Operations Analytics  
**Subject:** Where the 10-minute SLA breaks and which fixes come first  

## Summary
After removing 60 duplicate rows, replacing 23 impossible delivery times and 42 impossible distances with valid medians, and dropping 266 blank delivery records, 8,734 clean orders (5 October-1 November 2026) show **77.9025%** on-time performance (`<= 10` min) and **65.0905%** strict (`< 10` min), averaging **8.7362** minutes.

## Where It Breaks
Cluster averages hide sharp time-of-day failures. Three cells account for 1,323 orders and trail the fourth-lowest cell (`Powai | Evening`, **70.1717%**) by 18.67-61.91 points:
- `Andheri | Evening`: **8.2627%**
- `Koramangala | Evening`: **30.5785%**
- `Whitefield | Lunch`: **51.4986%**

A one-tailed Welch test confirms the gap (`8.1374` vs `12.0907` min, `p = 0.0000`), though post-hoc cell selection overstates significance.

## Drivers & Residuals
Because `evening_peak` and `riders_per_open_order` overlap (`r = -0.9607`), dropping `riders_per_open_order` yields a clean OLS model (`R^2 = 0.6790`): `evening_peak` (`+2.5454` min), `distance_km` (`+2.0674` min/km), `fruits_veg` (`+1.5656` min), and `items` (`+0.3472` min/item). Unexplained cluster residuals confirm localized store congestion in `Andheri` (`+0.9345` min) and `Koramangala` (`+0.3145` min).

## Recommendation & Next Step
1. **Launch Fix 1 first (50% evening-peak penalty cut):** saves **3,508.8728** total minutes (**1.2727** min/order across 2,757 orders) with fast surge-staffing rollout.
2. **Pair with Fix 3 (0.2 km distance trim):** saves **3,611.4015** total minutes (**0.4135** min/order across 8,734 orders) via re-zoning.
3. **Sequence Fix 2 (50% produce pick cut):** saves **1,480.2562** total minutes (**0.7828** min/order across 1,891 orders).

Validate Fix 1 via a 2-week shift-randomized A/B test in `Andheri` and `Koramangala`, tracking `on_time_pct`, strict SLA, blank share, and rider cost per order in **INR**.
