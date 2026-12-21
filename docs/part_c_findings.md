# Part C Findings — Regression Model, Fix Sizing, and Recommendation

## 1. Multicollinearity Check & Model Selection
- **Overlap detected:** `corr_evening_peak_riders = -0.9607` (`collinear_flag_070 = yes`, exceeding `|r| > 0.70`).
- **Why the full model's sign looks wrong:** In the full OLS (`full_model_n = 8734`, `full_model_r2 = 0.6792`), `riders_per_open_order` carries a positive coefficient (`full_coef_riders_per_open_order = 0.2662`), falsely implying more riders slow deliveries down. Because `evening_peak` and `riders_per_open_order` move almost identically in opposite directions, regression cannot cleanly separate their effects.
- **Final OLS model (dropping `riders_per_open_order`):** `final_model_n = 8734`, `final_model_r2 = 0.6790` (losing only `0.0002` R-squared). Every driver is statistically significant (`p_value = 0.0000`):
  - `intercept = 2.4396` minutes (`std_err = 0.0556`, `t = 43.8522`)
  - `items = 0.3472` minutes per item (`std_err = 0.0084`, `t = 41.2940`)
  - `distance_km = 2.0674` minutes per km (`std_err = 0.0209`, `t = 98.9902`)
  - `fruits_veg = 1.5656` minutes for `Fruits & Vegetables` orders (`std_err = 0.0389`, `t = 40.2297`)
  - `evening_peak = 2.5454` minutes during `19:00-22:59` (`std_err = 0.0345`, `t = 73.8099`)

## 2. Residual Check by Cluster (`actual - predicted`)
Global order attributes explain `67.90%` of delivery-time variance, leaving clear cluster-level gaps:
- **Slower than predicted (localized queue/dark-store bottlenecks):** `Andheri` (`+0.9345` min; actual `9.6446` vs predicted `8.7101`, `1463` orders), `Koramangala` (`+0.3145` min; `1482` orders), and `Whitefield` (`+0.1895` min; `1447` orders).
- **Faster than predicted (strong operational controls):** `Powai` (`-0.4657` min; `1437` orders), `HSR Layout` (`-0.4916` min; `1456` orders), and `Thane` (`-0.4986` min; actual `8.2602` vs predicted `8.7588`, `1449` orders).

## 3. Candidate Fixes Ranked by Total Minutes Saved
1. **Fix 3 — Trim average delivery distance by 0.2 km (re-zoning / routing):** `0.4135` min saved per order across `8734` orders = **`3611.4015` total minutes saved**. Highest network-wide ceiling, though micro-fulfillment re-zoning takes longer to roll out.
2. **Fix 1 — Cut `evening_peak` penalty by 50% (targeted peak rider surge):** `1.2727` min saved per order across `2757` evening orders = **`3508.8728` total minutes saved**. Nearly matches Fix 3 in total impact with **more than 3x the per-order relief** and faster deployment.
3. **Fix 2 — Cut `Fruits & Vegetables` pick penalty by 50% (pre-staging / dedicated picker):** `0.7828` min saved per order across `1891` produce orders = **`1480.2562` total minutes saved**.

## 4. Recommended Sequence & A/B Test Plan
- **Sequence:** Execute **Fix 1 first** (fastest peak SLA relief in `Andheri | Evening` and `Koramangala | Evening`), pair with **Fix 3** for sustained network-wide headroom, and deploy **Fix 2** selectively at high-produce dark stores. Note: all costs and budgets are tracked in **INR**.
- **A/B Test (Fix 1 — Evening Peak Rider Surge):**
  - **Unit & Duration:** Randomize `19:00-22:59` shifts over 2 weeks at `Andheri` and `Koramangala` dark stores (treatment = pre-positioned surge riders; control = current baseline staffing).
  - **Primary Metric:** `on_time_pct` (`delivery_min <= 10`) and `mean_delivery_min` during evening peak.
  - **Guardrail Metrics:** `on_time_pct_strict` (`delivery_min < 10`), `median_delivery_min`, `blank_delivery_min` share (must not rise above `0.0296`), and rider idle cost per order in **INR**.
  - **Success Criterion:** One-tailed Welch t-test (`alpha = 0.05`) confirming lower mean delivery time with no guardrail regression.
