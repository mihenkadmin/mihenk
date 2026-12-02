# lean-math tasks

| Task | Type | Source | Target | Rows | Check rows (statements) | Coverage | Fidelity | Mismatches | Main-path share | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| [task-001-window-step](task-001-window-step/) | exposition fidelity | one proof step in five expositions | original + compact | 103 | 38 (33) | 38/38 | 38/38 | 0 | 27/27 | done, not yet reviewed |
| [task-002-rubinstein-zeta-paper-v2](task-002-rubinstein-zeta-paper-v2/) | exposition fidelity | M. Rubinstein, zeta paper v2, Parts I–II | original (+ compact for main statements) | 418 | 130 (64) | 125/130 | 125/125 | 0 | 103/125 | done, not yet reviewed |
| [task-003-rubinstein-rh-outline-v1.5](task-003-rubinstein-rh-outline-v1.5/) | exposition fidelity | M. Rubinstein, rh-outline v1.5, Steps 1–4 and 15 | compact (+ original notes) | 83 | 52 (37) | 51/52 | 51/51 | 0 | n/a | done, not yet reviewed |
| [task-004-matrix-system-scalars](task-004-matrix-system-scalars/) | exposition fidelity (definitions) | D. Rui, outline, Definitions 3.1–3.5 (scalars and readings) | compact | 6 | 5 (5) | 5/5 | 5/5 | 0 | n/a | done, not yet reviewed |

The numbers come from `python3 scripts/mihenk_measure.py`. All located rows pass `scripts/check_table.py`: 535 in tasks 001–003 and 6 in task-004. The other 69 rows of tasks 001–003 have no location by design, for example notes, background facts and `not found` rows.

Tasks 001–003 are in the legacy v0 layout; task-004 is the first in format mihenk-v0 (see [schema/README.md](../../../schema/README.md)).

## Opening a new task

1. Create a folder `task-NNN-short-name`.
2. Copy [schema/claims_template.csv](../../../schema/claims_template.csv) to `table.csv`.
3. Write a README with: the source (address, version, date), the part of it that is checked, the target versions, and anything special about the task.
4. Follow the life of a task in [CONTRIBUTING.md](../../../CONTRIBUTING.md).
