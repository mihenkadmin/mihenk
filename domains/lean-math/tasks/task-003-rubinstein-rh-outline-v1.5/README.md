# task-003: Rubinstein's rh-outline, v1.5

**Type:** exposition fidelity. **Checked:** 2026-11-28. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım. **Layout:** legacy v0.

## Source

M. Rubinstein, rh-outline, **v1.5, 2026-11-27**: an outline of the shortened (compact) proof.
https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.tex

Checked: **Steps 1–4**, and **Step 15** (the GRH version). Later versions of the outline have not been re-checked.

## Target

The outline describes the **compact edition** (`72fead10`), so statements were compared with it. Where the original archive (`40e56bab`) has a clear counterpart, it is noted (`original counterpart (note)`), with Shore companion rows for those locations. The main-path share is "n/a", because Shore covers the original archive only.

## Result

| Number | Value |
|---|---|
| Check rows (statements) | 52 (37) |
| Coverage | 51/52 = 98% |
| Fidelity | 51/51 = 100% |
| Mismatches | 0 |
| Main-path share | n/a |

Verdicts: 13 `same`, 17 `equivalent`, 14 `equivalent (inside another statement)`, 7 `special case`, 1 `not found`.

Not scored (31 rows): 10 `original counterpart (note)` and 9 Shore companion rows; 8 `not expected in code`; 1 `different route (stated by the text)`; 3 notes.

## What the notes say

- **`not found` (A2.12).** The outline's proposition that the error term tends to 0 has no Lean statement: all 36 lines of the compact archive that mention `primeError` were read. This is not an error: the outline does not say it is in the code, and proves it itself.
- **A1.1, different route.** The outline explains Landau's idea on ψ(x) − x and says that the proof applies it to another sum; the code does the same (it applies the step to `primeError`).
- **A4.3, citation.** A file path is incomplete: the correct path is `Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean`.
- **A15.4, A15.9.** The outline defers these points to Steps 6 and 10, which are outside the checked part.

In this table, `source` gives the outline's version, step and statement.
