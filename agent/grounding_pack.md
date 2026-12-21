# Grounding Pack

## Facts

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Clean orders | 8734 | outputs/part_a_results.txt |
| 2 | On-time rate (<= 10 min) | 77.9025% | outputs/part_a_results.txt |
| 3 | Strict on-time rate (< 10 min) | 65.0905% | outputs/part_a_results.txt |
| 4 | Worst cell | Andheri Evening, 8.2627% | outputs/part_b_results.txt |
| 5 | Second worst cell | Koramangala Evening, 30.5785% | outputs/part_b_results.txt |
| 6 | Third worst cell | Whitefield Lunch, 51.4986% | outputs/part_b_results.txt |
| 7 | Bottleneck versus rest, mean minutes | 12.0907 vs 8.1374, H0 rejected | outputs/part_b_results.txt |
| 8 | Thane versus Powai | p = 0.2697, H0 not rejected | outputs/part_b_results.txt |
| 9 | Model R-squared | 0.6790 | outputs/part_c_results.txt |
| 10 | Rank 1: shorter_radius_0_5km | 9028.5037 minutes | outputs/part_c_results.txt |
| 11 | Rank 2: evening_peak_capacity | 7017.7456 minutes | outputs/part_c_results.txt |
| 12 | Rank 3: fruits_veg_picking | 2960.5123 minutes | outputs/part_c_results.txt |
| 13 | Flagged cluster | Andheri, residual +0.9345 min | outputs/part_c_results.txt |

## Decision guidelines
1. Read a fix ranking by total minutes and by where the minutes fall; a fix aimed at the worst cells may go first, with the reason stated.
2. A difference counts as real only if the one-tailed p-value is below 0.05; failing to reject is not proof of equality.
3. Never recommend a rollout from one number; check guardrails and run a randomised test first.
4. The three worst cells were picked after looking at the data, so their p-value overstates the evidence.
5. A regression coefficient is an association, not proof of what a fix will deliver.
