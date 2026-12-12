# lean-math tasks

| Task | Type | Source | Target | Rows | Check rows (statements) | Coverage | Fidelity | Mismatches | Main-path share | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| [task-001-window-step](task-001-window-step/) | exposition fidelity | one proof step in five expositions | original + compact | 103 | 38 (33) | 38/38 | 38/38 | 0 | 27/27 | done, not yet reviewed |
| [task-002-rubinstein-zeta-paper-v2](task-002-rubinstein-zeta-paper-v2/) | exposition fidelity | M. Rubinstein, zeta paper v2, Parts I–II | original (+ compact for main statements) | 418 | 130 (64) | 125/130 | 125/125 | 0 | 103/125 | done, not yet reviewed |
| [task-003-rubinstein-rh-outline-v1.5](task-003-rubinstein-rh-outline-v1.5/) | exposition fidelity | M. Rubinstein, rh-outline v1.5, Steps 1–4 and 15 | compact (+ original notes) | 83 | 52 (37) | 51/52 | 51/51 | 0 | n/a | done, not yet reviewed |
| [task-004-matrix-system-scalars](task-004-matrix-system-scalars/) | exposition fidelity (definitions) | D. Rui, outline, Definitions 3.1–3.5 (scalars and readings) | compact | 8 | 7 (5) | 6/7 | 6/6 | 0 | n/a | done, not yet reviewed |
| [task-005-rh-grh-statements](task-005-rh-grh-statements/) | **statement fidelity** | L. Alpöge's announcement; E. Bombieri (Clay); Wikipedia, fixed revision | original + compact + Mathlib | 36 | 4 (2) | 4/4 | 4/4 | 0 | n/a | done, not yet reviewed |
| [task-006-riemann-rev-paper-statements](task-006-riemann-rev-paper-statements/) | exposition fidelity | riemann-rev reading project, paper of 2 Dec 2026 (**written by Claude**), Theorems 1.1, 1.2, Corollary 1.3 | compact (+ one Mathlib row) | 4 | 3 (3) | 3/3 | 3/3 | 0 | n/a | done, not yet reviewed |
| [task-007-blueprint-rsad-three-nodes](task-007-blueprint-rsad-three-nodes/) | exposition fidelity | riemann-blueprint (`chrisflav/riemann-blueprint`), two of the three nodes flagged by Riemann Statement a Day (readings **made by Claude**) | original | 36 | 10 (10) | 10/10 | 7/10 | 3 | 10/10 | **provisional**, not yet reviewed by a person |
| [task-008-alpoge-statements-pilot](task-008-alpoge-statements-pilot/) | **statement fidelity** | L. Alpöge's announcement of 7 Dec 2026 (results named, not stated); Wikipedia and Fan–von Känel, fixed revisions | statements_only.tar.gz (5 of 41 files; no licence, not in this repository) | 21 | 5 (5) | 5/5 | 5/5 | 0 | n/a | **provisional**, not yet reviewed by a person |
| [task-009-blueprint-definitions-first-batch](task-009-blueprint-definitions-first-batch/) | exposition fidelity (definitions) | riemann-blueprint (`chrisflav/riemann-blueprint`), three definitions on the main path (first batch of a scan; blind first pass by a separate agent) | original | 39 | 17 (17) | 17/17 | 15/17 | 2 | 17/17 | **provisional**, not yet reviewed by a person |
| [task-010-blueprint-theorems-local-parameters](task-010-blueprint-theorems-local-parameters/) | exposition fidelity (theorem statements) | riemann-blueprint (`chrisflav/riemann-blueprint`), five theorems around local parameters on the main path (blind first pass by a separate agent) | original | 42 | 18 (18) | 18/18 | 8/18 | 10 | 18/18 | **provisional**, not yet reviewed by a person |
| [task-011-blueprint-zelevinsky-segments](task-011-blueprint-zelevinsky-segments/) | exposition fidelity (theorem statement) | riemann-blueprint (`chrisflav/riemann-blueprint`), one theorem node on the main path with 23 Lean names, Zelevinsky's classification by segments (blind first pass by a separate agent) | original | 29 | 12 (12) | 12/12 | 8/12 | 4 | 12/12 | **provisional**, not yet reviewed by a person |
| [task-012-openai-erh-384](task-012-openai-erh-384/) | **statement fidelity** | OpenAI, `openai/math` family 384 (12 Dec 2026): paper, catalogue entry and scope page of the extended Riemann hypothesis release (blind first pass by a separate agent) | openai/math `lean/` (Apache-2.0; not in this repository) | 13 | 8 (8) | 8/8 | 8/8 | 0 | n/a | **provisional**, not yet reviewed by a person |

The numbers come from `python3 scripts/mihenk_measure.py`. All located rows pass `scripts/check_table.py`: 535 in tasks 001–003, 7 in task-004, 36 in task-005, 4 in task-006, 35 in task-007, 21 in task-008, 39 in task-009, 42 in task-010, 29 in task-011 and 13 in task-012 (761 in all). The other 71 rows have no location by design, for example notes, background facts, `not found` and `not searched` rows: 69 in tasks 001–003, 1 in task-004 and 1 in task-007. Nineteen rows of tasks 005–006 point into Mathlib and need a Mathlib checkout (see task-005); without one they are UNVERIFIED. The rows of task-008 need the unpacked archive (see task-008), and those of task-012 a clone of `openai/math` (see task-012); without them they are UNVERIFIED.

Tasks 001–003 are in the legacy v0 layout; tasks 004–012 are in format mihenk-v0 with the reader columns (see [schema/README.md](../../../schema/README.md)).

## Opening a new task

1. Create a folder `task-NNN-short-name`.
2. Copy [schema/claims_template.csv](../../../schema/claims_template.csv) to `table.csv`.
3. Write a README with: the source (address, version, date), the part of it that is checked, the target versions, and anything special about the task.
4. Follow the life of a task in [CONTRIBUTING.md](../../../CONTRIBUTING.md).
