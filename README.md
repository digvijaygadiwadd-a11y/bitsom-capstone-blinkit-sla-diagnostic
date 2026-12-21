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

## AI-Help Note
An AI coding/writing assistant was used to structure scripts, format Markdown documentation, and verify consistency between `outputs/` and `docs/`. All data generation, cleaning, statistical tests, and OLS regressions run locally from the committed Python scripts.

