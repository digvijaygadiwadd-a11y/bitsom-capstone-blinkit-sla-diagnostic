# Part C Findings: Drivers, Fixes and Limits

## (a) Three fixes in the order I recommend

| Priority | Fix | Minutes saved (4 weeks) | Rank by minutes | Pattern addressed |
|---|---|---:|---:|---|
| 1 | `evening_peak_capacity` | 7017.7456 | 2 | Andheri Evening (8.2627%), Koramangala Evening (30.5785%) |
| 2 | `shorter_radius_0_5km` | 9028.5037 | 1 | All orders; no single bottleneck |
| 3 | `fruits_veg_picking` | 2960.5123 | 3 | Fruits & Vegetables (62.8239% on time) |

I put evening capacity ahead of the radius cut, although the radius cut saves more total minutes. Evening capacity saves 2.5454 minutes on each of 2757 evening orders (7017.7456 / 2757), where the two worst cells sit. The radius cut spreads 1.0337 minutes over each of 8734 orders (9028.5037 / 8734).

None of the three fixes directly targets Whitefield Lunch (51.4986% on time). It needs its own store-level investigation; cause unknown.

## (b) Full model versus final model

`riders_per_open_order` and `evening_peak` have a correlation of -0.9607, above the 0.70 limit. In the full model (R-squared 0.6792) the riders coefficient is +0.2662, which reads as "more riders, slower delivery". That sign is not credible: the two columns carry nearly the same information, so the model cannot separate them. Riders per open order also follows demand rather than being set directly. Dropping it leaves R-squared at 0.6790, and the evening-peak coefficient moves from 2.7852 to 2.5454. Items and distance are not collinear (-0.0158).

Final model (n = 8734, every p-value prints as 0.0000): delivery_min = 2.4396 + 0.3472 x items + 2.0674 x distance_km + 2.5454 x evening_peak + 1.5656 x fruits_veg.

## (c) What the model misses

Only Andheri is above the +0.5 minute flag, with a mean residual of +0.9345: its orders are slower than items, distance, time and category predict. Something specific to Andheri is missing from the model; cause unknown. The model also leaves 0.3210 of the variation unexplained (1 - 0.6790), so the minutes above are estimates, not promises.

## (d) A/B test for the first fix

- **Randomised unit:** each evening shift (19:00 to 22:59) at each Andheri and Koramangala store, over 2 weeks.
- **Control:** current rider roster. **Treatment:** added rider capacity.
- **Metric:** on-time rate per shift (`delivery_min <= 10`).
- **H0:** mean on-time rate with added capacity <= mean without it. **H1:** it is higher. One-tailed, alpha 0.05.
- **Guardrails:** `on_time_pct_strict`, `median_delivery_min`, blank delivery-time share, rider cost per order in INR.
- **Caveat:** the regression shows that evening orders are slower, not that adding riders will remove the gap. Correlation is not causation; store congestion or traffic could also explain it.
