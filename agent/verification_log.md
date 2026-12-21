# Verification Log

| claim_or_file | source_checked | status | notes |
|---|---|---|---|
| `orders_raw.csv` fingerprint (`9060`, `37016`, `59229`) | `outputs/fingerprint.txt` | verified | Exact match on re-run |
| Part A counts & rates (`rows_clean = 8734`, `77.9025%`, `65.0905%`) | `outputs/part_a_results.txt` | verified | Matches 6-step cleaning order |
| Part B bottlenecks & Welch tests (`p = 0.0000`, `p = 0.2697`) | `outputs/part_b_results.txt` | verified | Post-hoc & Type II caveats noted |
| Part C OLS (`r2 = 0.6790`, `r = -0.9607`) & residuals | `outputs/part_c_results.txt`, `outputs/part_c_residual_by_cluster.csv` | verified | `riders_per_open_order` dropped |
| Fix sizing minutes (`3611.4015`, `3508.8728`, `1480.2562`) | `outputs/part_c_results.txt` | verified | Ranked in `docs/part_c_findings.md` |
| `docs/executive_memo.md` length & currency | `docs/executive_memo.md` | verified | 278 words (<= 300), INR only, no images |
| `agent/baseline_run.md` & `agent/run_1.md` | `agent/agent_spec.md`, `agent/grounding_pack.md` | verified | No USD, no external links, refusal tested |
