# Domain: lean-math

Human-language mathematics (papers, notes, outlines, forum posts, announcements) audited against Lean 4 proofs.

| Folder | Content |
|---|---|
| [tasks/](tasks/) | One folder per task, each with `table.csv` and a README. |
| [benchmark/v0/](benchmark/v0/) | The first trust test for AI auditors, with its results. |
| [benchmark/v1/](benchmark/v1/) | Trust test v1, an open measure: items, rules and the fingerprint of the answer key, which opens on 15 January 2027 (UTC; first announced as 15 February 2027). |
| [cards/](cards/) | Mihenk Cards for Lean proofs. |

## Targets of the first case study

| Name in the tables | Repository | Version |
|---|---|---|
| original | `leanprover-community/riemann-hypothesis`, branch `original` | `40e56bab026552e089d7afcfeff08d2defb9c005` |
| compact | `lsernau/grh-lean`, folder `grh-compact` | `72fead10` |
| Mathlib | `leanprover-community/mathlib4`, the commit pinned in the compact edition's `lake-manifest.json` | `56a005855ea17e0b0958f73ec801ae140b0a1679` |
| Shore dataset | `james-shore/rh-proof-dependencies`, release asset `decls.csv.gz` | v0.2.1 |

Mathlib rows (from task-005 on) name `mathlib4` in `target_work`. The checker looks for a checkout in `../mathlib4`; without it these rows are UNVERIFIED. The original archive pins another Mathlib (`0df444a3`); task-005, row S2-b, records what was compared between the two.

**A derivative of the compact edition.** `leanprover-community/riemann-hypothesis`, branch `main`, continues to shorten the compact edition; at commit `22d546e5` (2026-11-29) it is 7,690 commits ahead of `72fead10`. Checked against `22d546e5` on 2026-12-02, none of the 80 compact-edition rows of tasks 001, 003 and 004 passes unchanged: 2 MOVED, 15 CHANGED, and 63 whose files are no longer at the same path. The tables are for `72fead10`; mapping them to the derivative would be a separate task.

Triade Labs cites the mirror `CocoSgt/riemann-hypothesis-lean` at `7cbf7a0`. Triade reports that its `src/` tree has the same git hash (`b41b516`) as `40e56bab`, and that the two commits differ only in `README.md` and `.gitignore` (G.R.H. Polymath Zulip, message 644540894, 2026-11-29). We have not checked this ourselves. The places Triade cited agree line for line with our clone.

## What is specific to Lean

**Main path.** A declaration is on the main path if the kernel proof terms of the five theorems in `src/Main.lean` use it, directly or through other constants. The source is Shore's column `in_cone`. Shore covers the original archive only, so main-path data exists only for rows that point into it.

**Compare with the main-path instance.** A Lean development often has several declarations with similar names, some unused. A claim is compared with the one the main theorem uses, and a citation of an unused one is recorded as `note: citation`.

**Structure fields.** Shore's `cone-decls` list names structures (such as `Ranks`) but not their fields. To see whether a field (such as `Ranks.k_even`) is used, look it up in Shore's `constants.csv.gz`, where fields have their own rows.

**Companion rows.** A row whose id ends in `-shore` points into `decls.csv.gz`: `needle` holds the declaration name, and `checked_claim` holds the `in_cone` value the checker must find. Its fingerprint is taken over the text `decl|file|start_line|end_line|in_cone` of the Shore record.

**Edition of a row.** Legacy rows say it in `edition` (it begins with `compact` or `original`). New rows say it in `target_work`; a `target_work` that names `mathlib4` points into Mathlib.

**Spelling.** Lean writes `3 / 2` with spaces, and names carry namespaces (`Deduction.zeroFree_of_rpow_window`). An empty search proves nothing until such variants have been tried.

**Names are case-sensitive.** `Formalism.BasicNotions.Scale.a` and `Formalism.BasicNotions.Scale.A` are different declarations, and so are `UpperTheory.Top.IsChiField` and `UpperTheory.Top.isChiField`. Every lookup must compare names exactly.

The checker's Lean-specific code is [scripts/plugins/lean_math.py](../../scripts/plugins/lean_math.py).
