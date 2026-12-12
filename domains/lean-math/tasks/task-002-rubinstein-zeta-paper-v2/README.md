# task-002: Rubinstein's zeta paper, v2, Parts I–II

**Type:** exposition fidelity. **Checked:** 2026-11-28; notes N1 and N2 closed on 2026-11-29. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım. **Layout:** legacy v0.

## Source

M. Rubinstein, zeta paper, **v2 working draft, 2026-11-22**:
https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.tex

Checked: the numbered statements of **Parts I and II**, and the Lean inputs the paper names for them. Later parts and later versions of the paper have not been checked.

**Re-check, 2026-12-12.** Compared with the version revised on 9 December 2026 (still called Version 2): no statement, number or page cited in the table has changed. The comparison covered the LaTeX source line by line with whitespace ignored, and the PDF page by page. The changes lie outside the statements cited in the table. Compared files: zeta-paper_v2.tex of 22 November 2026, SHA-256 e0f49211daeb4156c80f912469c601091f7863418c7b93bea237bae90a9c0500; zeta-paper_v2.tex revised 9 December 2026, SHA-256 d59bd74e378c3c45b5ec5fa9425bf1a69c9e8dae7ee90a23a199c5b051570c34.

## Target

The paper's Lean references are files of the **original archive** (`40e56bab`), so statements were compared with it. For the main statements, the counterpart in the **compact edition** (`72fead10`) is listed as well (`compact counterpart (not scored)`). Every original-archive location has a Shore companion row (`-shore`) with its main-path value.

**Search texts, v0.1.4.** The original archive has no licence file. In its rows, `needle` is now a name that occurs on the line, at most with its declaration keyword (as in `theorem X`), and `checked_claim` describes the line in our own words. Where the removed text showed a value or formula, `comment` gives it as mathematics. Each line is still pinned by its fingerprint, so the checker's results are unchanged. Rows changed: 50.

**Paths.** The `edition` column says which source a row points to. In rows whose `edition` begins with `compact`, `file` is relative to the folder `grh-compact/` of `lsernau/grh-lean` at `72fead10`, so `src/Lib/…` is `grh-compact/src/Lib/…` in that repository. In rows whose `edition` begins with `original`, `file` is relative to the root of `leanprover-community/riemann-hypothesis`, branch `original`, at `40e56bab`. Rows whose `edition` is `Shore rh-proof-dependencies v0.2.1` point to that dataset's file `decls.csv.gz`.

## Result

| Number | Value |
|---|---|
| Check rows (statements) | 130 (64) |
| Coverage | 125/130 = 96% |
| Fidelity | 125/125 = 100% |
| Mismatches | 0 |
| Main-path share | 103/125 = 82% |

Verdicts: 54 `same`, 19 `equivalent`, 27 `equivalent (inside another statement)`, 25 `special case`, 5 `not found`.

Not scored (288 rows): 184 Shore companion rows; 31 `not expected in code`; 19 `repeated in Part II (counted there)`; 10 `different route (stated by the text)`; 10 rows about the compact edition; 34 notes, 26 of them closed.

The 22 located rows off the main path are statements the paper proves with code that the main theorem does not use. That is not an error of the paper, but a reader who wants to follow the proof that was actually checked should know it.

## What the notes say

- **`not found` (II.20–II.23, II.29).** The paper argues cell by cell; the code goes directly through the character expansion (II.20–II.23) or gives the final form directly (II.29). The files searched are listed in each row.
- **N1 (translates), closed.** Shown from the code that, for ζ, the averaging group of the main path is the whole group, so the paper's statement is right (a chain of five steps, N1-a to N1-e).
- **N2 (e_L = 0), closed.** The paper's value e_L = 0 is confirmed in the code. The key lines were found by Triade Labs (M. D. Frustaci, G.R.H. Polymath Zulip, 2026-11-29) and checked by us in our clone. The full chain from `linkGLOBAL7_items` to `TopG` was not traced.
- **N5 (window exponent), correction.** The main path sets the window exponent in `TopPlug.lean`; a similar declaration (`plugWin`) is off the main path.
- **N6, N7, N9, N10 (citations).** In each case the paper cites a file that is not where the main path takes the statement from, or a form that differs slightly (N9: `√d` versus `rd_E`, which the paper itself explains in a remark). These are notes, not errors.
- **N11, N12 ("not used" claims), closed.** Where the paper says a file or form is not used by the final theorem, Shore confirms it.

In this table, `source` gives the paper's version, equation or note number, and page.
