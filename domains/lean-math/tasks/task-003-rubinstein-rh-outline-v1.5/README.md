# task-003: Rubinstein's rh-outline, v1.5

**Type:** exposition fidelity. **Checked:** 2026-11-28. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım. **Layout:** legacy v0.

## Source

M. Rubinstein, rh-outline, **v1.5, 2026-11-27**: an outline of the shortened (compact) proof.
https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.tex

Checked: **Steps 1–4**, and **Step 15** (the GRH version).

**Re-check, 2026-12-02.** Compared with version 1.5.7 (29 November 2026): §1–§4 and §15 are identical, and no row of the table is affected. The comparison covered the opening section (the list of steps, notation, background), the sections for Steps 1–4 and the Dirichlet section (Step 15), line by line with surrounding whitespace ignored. Version 1.5.7 adds a new subsection, "The argument in brief", to the opening section. Its claims have not been checked; one of them, that the factor 11 in Q = 18480 is unnecessary, concerns the topic of row A2.1-a, whose verdict is unaffected. The other changes in the compared range are in the summaries of Steps 10–11 and in two background paragraphs.

**Re-check, 2026-12-12.** Compared with version 1.5.14 (revised 11 December 2026): §1–§4 and §15 are identical, and no row of the table is affected. The comparison covered the sections for Steps 1–4 and Step 15, line by line with surrounding whitespace ignored. Only these sections were compared for this note. Compared files: version 1.5.7 rh-outline.tex, SHA-256 6579266bc0626e2f9335274e5ca7630673100618ac49e16e1936f16025ecdb18; version 1.5.14 rh-outline.tex, SHA-256 ef2129d8811e67b5bca99182086467e707866deb6b84e340180bf9fe2fe4689a.

## Target

The outline describes the **compact edition** (`72fead10`), so statements were compared with it. Where the original archive (`40e56bab`) has a clear counterpart, it is noted (`original counterpart (note)`), with Shore companion rows for those locations. The main-path share is "n/a", because Shore covers the original archive only.

**Search texts, v0.1.4.** The original archive has no licence file. In its rows, `needle` is now a name that occurs on the line, at most with its declaration keyword (as in `theorem X`), and `checked_claim` describes the line in our own words. Each line is still pinned by its fingerprint, so the checker's results are unchanged. Rows changed: 7.

**Paths.** The `edition` column says which source a row points to. In rows whose `edition` begins with `compact`, `file` is relative to the folder `grh-compact/` of `lsernau/grh-lean` at `72fead10`, so `src/Lib/…` is `grh-compact/src/Lib/…` in that repository. In rows whose `edition` begins with `original`, `file` is relative to the root of `leanprover-community/riemann-hypothesis`, branch `original`, at `40e56bab`. Rows whose `edition` is `Shore rh-proof-dependencies v0.2.1` point to that dataset's file `decls.csv.gz`.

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
- **A4.3, citation.** The outline gives the file as `Lib/Analytic/QuadraticTwist.lean`; that is a folder. The file is `src/Lib/Analytic/QuadraticTwist/ZeroFreeTwist.lean` (the outline writes paths without `src/`).
- **A15.4, A15.9.** The outline defers these points to Steps 6 and 10, which are outside the checked part.

In this table, `source` gives the outline's version, step and statement.
