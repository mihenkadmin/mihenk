# task-014: OpenAI's family 383, part 2: the abc conjecture over the integers, classical and effective

**Type:** statement fidelity (texts that describe a Lean formalization, against its comparator statements). **Checked:** 2026-12-12. Dates in this task, including `checked_on` in the table, are UTC days. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım; a first blind pass was made by a separate Claude agent. **Layout:** format mihenk-v0, with the reader columns. **Status: provisional.**

> **Provisional, not reviewed by a person.** The verdicts were reviewed only by other chats of the same auditor. A mathematician's review is needed before they are cited, above all for the `special case` rows that rest on our own arithmetic (AB1, AB2, AB14).
>
> **Same model family.** The blind pass and the final rows were both made by Claude. Agreement between them may reflect shared habits rather than independent confirmation.
>
> **Conflict of interest.** The audited work is OpenAI's. The auditor, Claude, is a model of Anthropic, a competitor of OpenAI. Every verdict is given with the file and line it rests on, so that it can be checked without trusting the auditor.

**Scope.** This task asks only whether each text says the same thing as the Lean statement it describes. It says nothing about whether the proofs, in Lean or in the papers, are correct.

## Why this task

The second part of family 383 of OpenAI's release of 12 December 2026 in `openai/math` (task-013 was the first). It takes the nine comparator statements on the abc conjecture over the integers: the classical forms (finiteness, the inequality with a constant, quality) and the effective ones (an explicit threshold and multiplier, the least multiplier, and its computation). The higher-dimensional abc statement and the four-term exceptional set are left for a later part.

## Source

Repository `openai/math`, commit `0a7d702ba75db81ba09de7600adeefcd637588c1` (12 December 2026), read on 2026-12-12, under the Apache License 2.0 (its `LICENSE`). We paraphrase the texts in our own words and quote at most a few words.

| Text | File | Blob |
|---|---|---|
| Paper "The abc conjecture", December 11, 2026 edition: abstract, introduction, Theorem on effective abc, remarks, Theorem on exceptional ranges (lines 90–272) | [`preprints/The-abc-conjecture-December-11-2026/build/main.tex`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex) | `c6e8f56d` |
| Paper "Vojta's conjecture and strong Bombieri–Lang", Corollary "Three marks" (lines 308–319) | `preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex` | `4db3eaad` |
| Scope of the Lean formalization (line 11, comparator table lines 23–26) | [`lean/docs/383.md`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/383.md) | `645b11f9` |
| Catalogue entry 383 (line 9405) | `CONTENTS.md` | `e8bb2694` |

The catalogue summarizes the manuscripts' results (CONTENTS.md:7-9; README.md:7, 21); its Lean link marks that a formalization exists, not which sentences it covers. The one catalogue row (AB12) carries this note.

## Target

The same commit, folder `lean/`. Paths in `target_file` are relative to the repository root; in the reader columns and comments they are relative to `lean/`, and a bare line number refers to the row's own file.

| File | Blob | What it holds |
|---|---|---|
| `lean/ComparatorChallenges/ClassicalABC.lean` | `d8cb73a2` | `abc` (:46), `abc.variants.lt_constant_mul` (:55), `abc.variants.quality` (:64), with `sorry`; header "The Formal Conjectures Authors", Apache 2.0, modified |
| `lean/ComparatorChallenges/EffectiveABC.lean` | `3a39f34c` | the constants (:19–31), the search space and optimum (:35–55), `log_radical_bound` (:59), `explicit_abc_bound` (:67), `strict_cutoff` (:73), `optimal_multiplier` (:79), `primrec_maximizers` (:86), `primrec_optimum` (:96), with `sorry` |
| `ClassicalABC.json`, `EffectiveABC.json` | `9d38b566`, `4fc48242` | solution modules, theorem names, permitted axioms |
| `lean/OAI/NumberTheory/ABC/` (332 files; `Main.lean` `fe9a60fa`, `Effective/Main.lean` `54bc839c`) | tree `45feafde` | the solution modules; read for the notes |

To check the rows, clone `openai/math` next to the mihenk folder as `openai-math` and check out the commit above (see task-012).

**Main path: n/a**, as in task-012.

## Method

As in task-013: a blind pass by a separate Claude agent on the texts (the abc paper's lines 1–300, the Vojta paper's lines 295–335), the two comparator files with their `.json`, the solution folder, and fixed instructions; then our own pass, written without looking at the blind pass, and a comparison. The instructions asked both passes to compare numbers and definitions exactly (the threshold, the form of $K_\varepsilon$, whether $\varepsilon$ is real or rational, the radical) and to check whether the computability statements are uniform in $\varepsilon$ or could hold trivially. Where a text's statement follows from a comparator statement only through a short argument of ours, the row says so and gives the argument. Searches were made on a sparse checkout of `lean/` at the pinned commit. The blind pass wrote its scripts in its own folder; its tool calls could not be inspected independently.

## Result

| Number | Value |
|---|---|
| Check rows (statements) | 15 (15) |
| Coverage | 14/15 |
| Fidelity | 14/14 |
| Mismatches | 0 |
| Main-path share | n/a |

Other rows: 4 notes (two `reading`, one `in code, not in text`, one `citation`). All 18 located rows pass the checker.

| Row | Text | Verdict | Where in the code |
|---|---|---|---|
| AB1 | paper: effective abc, threshold $\mathrm{tow}_6(10^{15}N)$ | special case | `ComparatorChallenges/EffectiveABC.lean:59` |
| AB2 | paper: $K_\varepsilon=\mathrm{tow}_6(10^{15}N)$ | special case | `ComparatorChallenges/EffectiveABC.lean:67` |
| AB3 | paper: least $K_\varepsilon$ computable for rational $\varepsilon$ | special case | `ComparatorChallenges/EffectiveABC.lean:96` |
| AB4 | paper: the abc conjecture | equivalent | `ComparatorChallenges/ClassicalABC.lean:55` |
| AB5 | scope page: explicit bound | same | `ComparatorChallenges/EffectiveABC.lean:67` |
| AB6 | scope page: least $K_\varepsilon$ attained below a cutoff | same | `ComparatorChallenges/EffectiveABC.lean:79` |
| AB7 | scope page: maximizing triples, primitive recursive | same | `ComparatorChallenges/EffectiveABC.lean:86` |
| AB8 | scope page: $K_\varepsilon^q$ exactly, $K_\varepsilon$ to any precision | same | `ComparatorChallenges/EffectiveABC.lean:96` |
| AB9 | scope page: finiteness of exceptions | same | `ComparatorChallenges/ClassicalABC.lean:46` |
| AB10 | scope page: the uniform inequality | same | `ComparatorChallenges/ClassicalABC.lean:55` |
| AB11 | scope page: finiteness above quality $1+\varepsilon$ | same | `ComparatorChallenges/ClassicalABC.lean:64` |
| AB12 | catalogue: least $K_\varepsilon$ computable | special case | `ComparatorChallenges/EffectiveABC.lean:96` |
| AB13 | Vojta paper, Corollary "Three marks": computable $C'(\eta)$ | special case | `ComparatorChallenges/EffectiveABC.lean:67` |
| AB14 | paper: exceptional ranges | special case (low confidence) | `ComparatorChallenges/EffectiveABC.lean:59` |
| AB15 | paper: sharpness remarks | **not found** | — |

## What the rows say

**The scope page and the comparator statements agree (AB5–AB11).** Each claim on the scope page and each row of its comparator table is stated by the comparator file in the same terms. The four comparator links in `lean/docs/383.md` (lines 23–26) point at the statements they name.

**The paper's numbers are not the code's (AB1, AB2, note AB-n1).** The paper gives the threshold and multiplier $\mathrm{tow}_6(10^{15}N)$ with $N=1+\lceil 1/\varepsilon\rceil$. The code defines its own constants: cutoff$(\varepsilon)=3^{H(\eta)}$, with $\eta=\varepsilon/(1+2\varepsilon)$ and $H$ built from $2^{\lceil 64000/\eta\rceil}$ and the exponents 50 and 3. The paper's number does not occur in the code. By our arithmetic (in row AB1) the code's threshold and multiplier are far smaller, so the paper's inequality and its multiplier follow from the comparator statements; we rate these rows `special case`, not `mismatch`. The blind pass reached the same comparison independently.

**Computability (AB3, AB7, AB8, AB12, AB13, note AB-n2).** The comparator statements ask for one pair of primitive recursive functions of the numerator and denominator of $\varepsilon$, so they are uniform in $\varepsilon$ and do not hold trivially, as a separate function for each $\varepsilon$ would. They therefore say more than "computable" in the paper, the catalogue and the Vojta paper's corollary.

**Exceptional ranges (AB14).** No comparator statement counts exceptional ranges, and the scope page does not claim this theorem. The count follows from `log_radical_bound` by a short argument of ours, given in the row; the blind pass made the same deduction. A plain `not found` would also be defensible; we give `special case` with low confidence and the argument, so that a reader can check it.

**Sharpness (AB15).** The paper's remarks that the exponent cannot go below one, and that exponent one with a fixed constant fails, are not stated in Lean; the scope page does not claim them.

**Proof status (note AB-n3, information only).** The solution modules prove the nine statements (`ABC/Main.lean` :46, :63, :93; `ABC/Effective/Main.lean` :24, :56, :62, :68, :75, :86). The `.json` files permit only propext, Quot.sound and Classical.choice. A text search of the OAI modules imported by the two solution modules (507 and 569), with comments removed, found no `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by` or `extern`. Mathlib was not searched, and `#print axioms` was not run.

**Blind pass compared.** The blind pass made 21 scored rows (9 `same`, 4 `equivalent`, 6 `special case`, 2 `not found`) and 29 notes. It agrees with ours on every row of the scope page and on the paper's effective theorem, including the comparison of thresholds and the reading of the computability statements as uniform. From it we took two rows and one note: the theorem on exceptional ranges as `special case` by deduction (AB14, which we had first rated `not found`), the sharpness remarks (AB15), and the docstring of the solution module, which credits the effective bound to a paper with another title, not present in the repository (note AB-n4). It counted the two sharpness remarks as two rows; we give one.

No row finds a text that states something different from a comparator statement.

## Not evaluated

- Whether the proofs are correct, in Lean or in the papers; whether the paper's own threshold $\mathrm{tow}_6(10^{15}N)$ is what its proof gives.
- abc over number fields, the higher-dimensional statement and the four-term exceptional set (a later part), and the rest of family 383.
- The abc paper beyond lines 90–272 and its other main theorems (moving binary forms, uniform heights on curves).
- A comparison of OpenAI's Lean statements with L. Alpöge's (task-008) or with other formalizations.
