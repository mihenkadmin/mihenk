# lean-math tasks

| Task | Type | Source | Target | Rows | Check rows (statements) | Coverage | Fidelity | Mismatches | Main-path share | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| [task-001-window-step](task-001-window-step/) | exposition fidelity | one proof step in five expositions | original + compact | 103 | 38 (33) | 38/38 | 38/38 | 0 | 27/27 | done, not yet reviewed |
| [task-002-rubinstein-zeta-paper-v2](task-002-rubinstein-zeta-paper-v2/) | exposition fidelity | M. Rubinstein, zeta paper v2, Parts I–II | original (+ compact for main statements) | 418 | 130 (64) | 125/130 | 125/125 | 0 | 103/125 | done, not yet reviewed |
| [task-003-rubinstein-rh-outline-v1.5](task-003-rubinstein-rh-outline-v1.5/) | exposition fidelity | M. Rubinstein, rh-outline v1.5, Steps 1–4 and 15 | compact (+ original notes) | 83 | 52 (37) | 51/52 | 51/51 | 0 | n/a | done, not yet reviewed |

The numbers come from `python3 scripts/mihenk_measure.py`. All 535 located rows pass `scripts/check_table.py` (the other 69 rows have no location by design, for example notes, background facts and `not found` rows).

All three tables are in the legacy v0 layout (see [schema/README.md](../../../schema/README.md)).

## Opening a new task

1. Create a folder `task-NNN-short-name`.
2. Copy [schema/claims_template.csv](../../../schema/claims_template.csv) to `table.csv`.
3. Write a README with: the source (address, version, date), the part of it that is checked, the target versions, and anything special about the task.
4. Follow the life of a task in [CONTRIBUTING.md](../../../CONTRIBUTING.md).
