# task-001: the window step in five expositions

**Type:** exposition fidelity. **Checked:** 2026-11-29. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım. **Layout:** legacy v0, with extra columns.

One proof step, the Landau-type **window step**, is stated in five different expositions. This task links all five to the Lean code, which serves as their common coordinate system. Each row shows how a source's version of the step differs from the code: the window, the exponent, the sign condition, the treatment of the pole at s = 1.

**Paths.** The `edition` column says which source a row points to. In rows whose `edition` begins with `compact`, `file` is relative to the folder `grh-compact/` of `lsernau/grh-lean` at `72fead10`, so `src/Lib/…` is `grh-compact/src/Lib/…` in that repository. In rows whose `edition` begins with `original`, `file` is relative to the root of `leanprover-community/riemann-hypothesis`, branch `original`, at `40e56bab`. Rows whose `edition` is `Shore rh-proof-dependencies v0.2.1` point to that dataset's file `decls.csv.gz`.

## Result

| Source | Check rows | Located | Mismatches | Main-path share |
|---|---|---|---|---|
| Z: Zhang | 15 | 15 | 0 | 15/15 |
| R: Rubinstein, zeta paper | 7 | 7 | 0 | 7/7 |
| O: Rubinstein, rh-outline | 4 | 4 | 0 | n/a (compact) |
| T: Tao | 5 | 5 | 0 | 5/5 |
| N: Naskręcki | 7 | 7 | 0 | n/a (compact) |
| **all** | **38 (33 statements)** | **38** | **0** | **27/27** |

Verdicts: 16 `same`, 16 `equivalent`, 2 `equivalent (inside another statement)`, 4 `special case`. Not scored: 4 `different route (stated by the text)`, 8 notes and 12 hub rows, plus 41 Shore companion rows.

Computed with `python3 scripts/mihenk_measure.py --csv domains/lean-math/tasks/task-001-window-step/table.csv --by-prefix`.

## The hub

The window step is not the same lemma in the two editions, so the hub has three parts:

- **M1o (original): Landau criterion on windows.** `Deduction.zeroFree_of_rpow_window` (`.../LandauTheorems/ZeroFreeOfRpowWindow.lean:11`) gives the conclusion from an upper bound `Gm F y ≤ C y^θ` on windows `[Y, Y^(1+δ)]`, with Y arbitrarily large. On the main path, `la = 1 + δ = 3/2` (`.../ThirdPlaceSeries/TopPlug.lean:14`).
- **M1c (compact): Landau criterion without windows.** `IsPolar.landau` (`src/Lib/Analytic/Landau/PolarLandau.lean:88`) uses an eventual bound together with nonnegative residues on the real axis. It is applied in `entireL_ne_zero_of_primeError_le` (`src/New/Endgame/OneSidedCriterion.lean:28`).
- **M2 (compact): a window lemma that chooses the scale.** `IsPolar.exists_window_sub_mul_le` (`OneSidedCriterion.lean:73`) finds a good point u in `[t, t^2]`. It is not a zero-free criterion; it feeds the one-sided bound `eventually_primeError_le_rpow`.

## Sources

Times are UTC.

| Prefix | Source | Version / date | Address |
|---|---|---|---|
| Z | R. Zhang, *A preliminary note on Alpöge's proposed proof of GRH* | hexagonmath 2611.00809v2 (v2, 2026-11-22) | https://hexagonmath.org/pdf/2611.00809v2 |
| R | M. Rubinstein, zeta paper | v2 working draft, 2026-11-22 | https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.tex |
| O | M. Rubinstein, rh-outline | v1.5, 2026-11-27 | https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.tex |
| T | T. Tao, G.R.H. Polymath Zulip, channel *Extensions of the proof*, topic *Bypassing the Riemann zeta function to prove the error term* | message 644413169, 2026-11-28 22:08; J. Park's reply, message 644461624, 2026-11-29 05:31 | links in the table |
| N | B. Naskręcki, riemann-rev, *The condensed Lean proof of RH and GRH: a reading*, first handout | working draft 2026-11-28, read 2026-11-29 | https://nasqret.github.io/riemann-rev/writeup/handout.pdf |

The PDF sources (Z, N) were read from extracted text, in which some formulas are garbled. Rows that depend on such a formula say so. Zulip messages are summarised and linked, not reproduced.

**Re-check of the sources, 2026-12-03.**
- **N.** The handout has a newer working draft, dated 2 December 2026 (repository `nasqret/riemann-rev`, file `writeup/handout.pdf`, changed at commit `653d25a2`). Rows N1–N8 were read from the draft of 28 November (commit `9b3e7d16`). The two PDFs differ in six objects: the date on the title page, the way thousands are typeset in a reading-status list on three pages (`3\,016` became `3 016`), the document metadata and the cross-reference table. No row of this table is affected. Method: the objects of the two PDFs were compared one by one, and the changed page contents were decoded.
- **Z, R, T.** No newer version: Zhang's note is still v2 (no v3 at hexagonmath), and the zeta paper is still the v2 draft. Zulip shows the last edits of the two messages at 2026-11-28 22:09 and 2026-11-29 05:34 UTC, within minutes of posting, and none since.
- **O.** The outline is now version 1.5.7. Its §1–§4, which contain the steps cited by rows O1–O6, were compared with version 1.5 in task-003 and are identical.

**Note on source T, 2026-12-04.** In the same topic, T. Tao wrote on 4 December 2026 at 12:25 UTC ([message 646105992](https://rh-polymath.zulipchat.com/#narrow/channel/658554-Extensions-of-the-proof/topic/Bypassing.20the.20Riemann.20zeta.20function.20to.20prove.20the.20error.20term/near/646105992)), in reply to a question there (message 646077697), that "ε large enough" in his sketch was a typo for ε small enough, or 1/ε large enough. This is the direction our rows assume: ε small in the exponent (T2), and 1/ε as the proof parameter that corresponds to the code's σ (T3). Message 644413169 itself is unchanged (last edit 2026-11-28 22:09 UTC). The rows keep the label "our reading", and no verdict changes.

**Search texts, v0.1.4.** The original archive has no licence file. In its rows, `needle` is now a name that occurs on the line, at most with its declaration keyword (as in `theorem X`), and `checked_claim` describes the line in our own words. Where the removed text showed a value or formula, `comment` gives it as mathematics. Each line is still pinned by its fingerprint, so the checker's results are unchanged. Rows changed: 30.

## Extra columns

| Column | Content |
|---|---|
| `hub` | Which part of the hub the row belongs to: `M1o`, `M1c` or `M2`. |
| `source_location` | Where the statement is in the source, with the source's address and version. |
| `window_exponent`, `epsilon`, `sign_condition`, `large_Y_condition`, `pole_at_s1`, `conclusion_form`, `applied_to` | The conditions of the step as each source states them, so that the sources can be compared column by column. Empty where the row is not about that condition. |
| `our_reading` | `yes` marks equalities that are our own reading, for example an algebraic identity or a matching of proof parameters, and are not stated in Lean. |

In this table, `source` holds a short paraphrase of the source's statement.
