# Verification Log

## Claims from the guided reply (agent/run_1.md)

| # | Claim | Checked against (file and value) | Verdict |
|---|---|---|---|
| 1 | On-time rate 77.9025%, strict 65.0905% | outputs/part_a_results.txt: on_time_pct = 77.9025, on_time_pct_strict = 65.0905 | supported |
| 2 | Andheri Evening is worst at 8.2627% | outputs/part_b_results.txt: bottleneck_1_on_time_pct = 8.2627 | supported |
| 3 | evening_peak_capacity saves 7,017.7456 minutes | outputs/part_c_results.txt: fix_rank_2_minutes_saved = 7017.7456 | supported |
| 4 | shorter_radius_0_5km has the highest total, 9,028.5037 minutes | outputs/part_c_results.txt: fix_rank_1_minutes_saved = 9028.5037 | supported |
| 5 | Exact one-tailed p-values are not in the grounding pack | agent/grounding_pack.md fact 8: p = 0.2697 | contradicted |

## Defects found
1. The guided reply says exact one-tailed p-values are not in the grounding pack, yet the pack gives p = 0.2697 and the reply itself quotes it. Only the exact value for the bottleneck test is missing from the pack.
2. The baseline reply brings in outside claims (a January 2026 change to the delivery promise, a store count of 2,751) that cannot be checked against any file in this project.
3. The baseline reply names causes such as lift queues and congestion with no data from this project, and its three fixes have no minutes saved.

## Baseline versus guided
The grounding pack replaced general industry commentary with the three measured bottleneck cells and three sized fixes. It also made the reply state limits such as selection bias and unknown cause. It did not remove every error, because the guided reply still misstated what the pack contained.
