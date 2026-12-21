# Blinkit Delivery SLA Diagnostic - BITSoM-BA-2603 Capstone

Reproducible Python analysis diagnosing where Blinkit's 10-minute delivery SLA breaks across 4 weeks of synthetic order data (`seed = 4040`), testing statistical gaps, modeling delivery-time drivers with OLS regression, sizing operational fixes, and governing an AI operations assistant.

## Fingerprint (`outputs/fingerprint.txt`)

    orders_raw.csv rows = 9060
    sum of items = 37016
    sum of store_id = 59229

## Run Order (from repository root)

    pip install -r requirements.txt
    python generate_data.py
    python code/part_a.py
    python code/part_b.py
    python code/part_c.py

## Repository Layout
- `generate_data.py`, `helpers.py` - provided scripts (unchanged)
- `code/` - `part_a.py`, `part_b.py`, `part_c.py`
- `outputs/` - `fingerprint.txt`, `part_a_results.txt`, `part_b_results.txt`, Part B CSV tables, `part_c_results.txt`, `part_c_regression.csv`, `part_c_residual_by_cluster.csv`
- `docs/` - `kpi_tree.md`, `data_dictionary.md`, `part_b_findings.md`, `part_c_findings.md`, `chart_spec.md`, `executive_memo.md`
- `agent/` - `agent_spec.md`, `grounding_pack.md`, `baseline_run.md`, `run_1.md`, `verification_log.md`
- `data/` - generated locally and excluded via `.gitignore`

## Cleaning Rules and Why

1. Duplicates are dropped because an exact copy would count one order twice.
2. Defects are counted after de-duplication so each problem is counted once.
3. Cluster and category text is standardised so one place or product group is not split across spellings.
4. Impossible values are replaced by the median of valid values, which extreme typing errors cannot distort.
5. Blank delivery times are dropped because filling them would invent the outcome being measured.
6. Derived columns apply one definition of hour, band and on-time across all Parts.

The medians (9.0000 minutes and 1.8000 km) were computed on the de-duplicated table before any value was replaced.

## AI-Help Note
An AI assistant helped review and rewrite code/part_c.py, structure the other scripts, and draft the documents in docs/ and agent/. All numbers come from running the committed scripts.
