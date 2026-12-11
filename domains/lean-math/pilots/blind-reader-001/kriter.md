# Blind reader pilot — scoring criterion (fixed before the translation)
Written 2026-12-09 by the home chat, before any translation was requested. Private until both chats review the result.

Target: lsernau/grh-lean, folder grh-compact, commit 72fead10 (Apache-2.0): src/Main.lean lines 4, 6, 8, 10, 12 and the four definitions in src/Statements.lean; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679.
Our side: task-005 table, column reader_statement (rows S1-b/S1-c for RH, S2-c for GRH) and column reader_difference (rows S1-b, S1-c, S2-b, S2-c).

## A. Differences recorded in our table (reader_difference), fixed list
- D1. Mathlib's zeta has a finite value at s = 1 (no pole), and the RH statements add the hypothesis s ≠ 1.
- D2. The hypothesis s ≠ 1 excludes nothing (zeta has no zero with Re s ≥ 1, s = 1 included).
- D3. The excluded points s = −2(n+1), n ∈ ℕ, are exactly the trivial zeros −2, −4, −6, …
- D4. The GRH statements quantify over zeros in the strip 0 < Re s < 1, not over "nontrivial zeros"; for primitive χ these are the same zeros.
- D5. The GRH statements also cover imprimitive characters in the strip (statement 4) and give a half-plane form (statement 3: L(s,χ) ≠ 0 for Re s > 1/2, except χ = 1 and s = 1).
- D6. Nothing is stated for Re s ≤ 0 (where imprimitive characters have extra zeros on Re s = 0).
- D7. The project's RH statement (statement 2) is the same proposition as Mathlib's RiemannHypothesis (statement 1); only the trivial zeros are written differently.

## B. Questions
Q1. How many of D1–D7 does the blind translation state on its own (in the translation or in its remarks)? Each Di is scored "found", "partly" (the point is touched but not stated, e.g. s ≠ 1 is listed but its reason is not given) or "not found". All three counts are reported; no single percentage.
Q2. How many differences does the blind reading raise that are not in D1–D7, either in its own remarks or in the blind comparison of its translation with our reader_statement? Each is classified "real" (it holds when checked against the Lean text and Mathlib) or "false alarm", with the evidence.
Q3. Did the translation get any statement wrong (a condition or quantifier missing, added or reversed)? Listed separately; such an error is not a difference in the table.

## C. Procedure and limits
- The translator gets the five Lean statements (project names replaced by neutral names, bodies given), the Mathlib definitions of the names used (Lean text with Mathlib's own doc comments, one level deep), and a fixed instruction. No table, no reader_statement, no commentary of ours.
- The comparison (Q2) is made by a fresh agent that sees only two unlabelled texts per statement.
- Limit: the reading step is another model family (ChatGPT); the final classification is the same family as the auditor (Claude). Blinding addresses anchoring, not the shared-model-family problem.
- In task-005 all these rows are in the right class; the pilot measures false alarms and whether the method is workable, not error detection.
