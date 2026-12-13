# task-015: OpenAI's family 379: six scope-page claims that no comparator statement covers

**Type:** statement fidelity (texts that describe a Lean formalization, against its comparator statements). **Checked:** 2026-12-13. Dates in this task, including `checked_on` in the table, are UTC days. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım; a first blind pass was made by a separate Claude agent. **Layout:** format mihenk-v0, with the reader columns. **Status: provisional.**

> **Provisional, not reviewed by a person.** The verdicts were reviewed only by other chats of the same auditor. A mathematician's review is needed before they are cited, above all for the two claims that rest on a composition of ours (rows EG-n1 and VH-n1).
>
> **Same model family.** The blind pass and the final rows were both made by Claude. Agreement between them may reflect shared habits rather than independent confirmation.
>
> **Conflict of interest.** The audited work is OpenAI's. The auditor, Claude, is a model of Anthropic, a competitor of OpenAI. Every verdict is given with the file and line it rests on, so that it can be checked without trusting the auditor.

**Scope.** This task asks only whether each text says the same thing as the Lean statement it describes. It says nothing about whether the proofs, in Lean or in the papers, are correct.

## Why this task

Family 379 of OpenAI's release of 12 December 2026 in `openai/math` covers tensor geometry and arithmetic complexity. Its scope page, `lean/docs/379.md`, says that Lean proves several results that its comparator table (lines 77–94) does not list. This task takes six such sentences: Euclidean prices over every field (line 17, first sentence), the mean-width law and the half perimeter (line 17, third and fourth sentences), border circuits for the square grid (line 29), Hamiltonian cycle and the permanent (line 35), polynomial multiplication by integer circuits (line 47) and matrix multiplication with division (line 69). For each it asks whether a comparator statement covers it and, if not, where the solution folder proves it. The rest of the family, including the results in the comparator table, is left for later tasks.

## Source

Repository `openai/math`, commit `0a7d702ba75db81ba09de7600adeefcd637588c1` (12 December 2026), read on 2026-12-13, under the Apache License 2.0 (its `LICENSE`). We paraphrase the texts in our own words and quote at most a few words.

| Text | File | Blob |
|---|---|---|
| Scope of the Lean formalization for family 379 (lines 17, 29, 35, 47, 69; comparator table lines 77–94) | [`lean/docs/379.md`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/379.md) | `b1a85631` |
| Papers, read for comparison only: Euclidean geometry (`build/intro.tex` 174–177, `build/ew.tex` 161–166, `build/ports.tex` 4–15), paths, trees and grids (`build/intro.tex` 40–50), Hamiltonian cycle (`build/intro.tex` 20–24, 104–111), finite Fourier transforms (`build/packing.tex` 9–15), matrix multiplication (`build/intro.tex` 26–32) | `preprints/…-November-24-2026/build/` | `badaa033`, `d01621a9`, `80a62e15`, `6a9432e7`, `aaa49120`, `3d3aff18`, `82b36d92` |

## Target

The same commit, folder `lean/`. Paths in `target_file` are relative to the repository root; in the reader columns and comments they are relative to `lean/`, and a bare line number refers to the row's own file.

| File | Blob | What it holds |
|---|---|---|
| `lean/ComparatorChallenges/ArithmeticHierarchy.lean`, `VPVNP.lean`, `UniformFourier.lean`, `MatrixExponent.lean`, with their `.json` | `3d83fc14`, `617a845f`, `5f9657e7`, `3dad3958` | the closest comparator statements: `strict_inclusions` (:210), `vp_ne_vnp` (:52), `convolution_main` (:330), `square_exponent` (:107) |
| `lean/OAI/Hierarchy/PrimeFlats.lean`, `PaperBounds.lean`, `FixedGridCircuit.lean`, `GridSeparation.lean` | `e22ae0b1`, `e6a5e2b2`, `ff1f3a45`, `ba0cab17` | flats over the prime fields, their transfer to all fields, the grid witness and its conditional sibling |
| `lean/OAI/LinearAlgebra/SpectralBooks/SpectralFlatLaw.lean`, `CompanionGeometry.lean`, `DivisionExponent.lean` | `66a12acb`, `e225097d`, `e2170d65` | the mean-width law, the case split on Euclidean prices, the exponent with division |
| `lean/OAI/Computability/VPVNP/Separation.lean` | `351ad0b4` | `corollary12` |
| `lean/OAI/LinearAlgebra/FiniteFourier/IntegralConvolutionTheorem.lean` | `5a49c9d2` | `integralConvolutionBound` |

To check the rows, clone `openai/math` next to the mihenk folder as `openai-math` and check out the commit above (see task-012); without the clone the rows are UNVERIFIED, never FAIL.

**Main path: n/a**, as in task-012.

## Method

As in tasks 013 and 014: a blind pass by a separate Claude agent on the scope page, excerpts of the five papers, the four comparator files with their `.json`, the four solution folders (`LinearAlgebra/SpectralBooks`, `LinearAlgebra/FiniteFourier`, `Hierarchy`, `Computability/VPVNP`; 14,326 Lean files) and fixed instructions; then our own pass, written without looking at the blind pass, and a comparison. Each claim gets one scored row against the comparator statements and one located note row giving where the solution folder proves it; where that takes more than one theorem, the note row says that the composition is ours and writes out the step. Searches were made on a sparse checkout of `lean/` at the pinned commit: all 715 Lean files of `lean/ComparatorChallenges/` for the terms named in each scored row, and the solution folders for the theorems. The blind pass wrote its scripts in its own folder; its tool calls could not be inspected independently.

## Result

| Number | Value |
|---|---|
| Proved in the solution modules (not a comparator statement) | **6 of 6** (PM1 in part) (2 by one theorem: HC1, MD1; 2 by one theorem and one step of ours: EG2, PM1; 2 by a composition of ours: EG1, VH1) |
| Claims with nothing in Lean | 0 |
| Part of one claim not stated in Lean | PM1: carrying the product of two variable polynomials to every field (stated only for a fixed operand; the step is ours) |
| Check rows against the comparator statements (statements) | 6 (6) |
| Coverage | 0/6 |
| Fidelity | n/a |
| Mismatches | 0 |
| Main-path share | n/a |

Coverage and fidelity count only the comparator statements. Here no comparator statement covers any of the six claims, so coverage is 0/6 although all six are proved in the solution modules. Claims that Lean does not prove at all would be counted separately; there are none. Other rows: 8 notes (seven `reading`, one `adjacent step`). All 8 located rows pass the checker.

| Row | Scope-page claim | Against the comparator statements | Where the solution folder proves it |
|---|---|---|---|
| EG1 | Euclidean prices over every field, any finite dimension (line 17) | **not found** | composition: `prime_flats` (`Hierarchy/PrimeFlats.lean:15`) with `all_dimensions` (`Hierarchy/PaperBounds.lean:14`) (EG-n1) |
| EG2 | mean width on a CAT(0) chart; half perimeter for three sites (line 17) | **not found** | `flatDiagonalLaw_chart` (`SpectralBooks/SpectralFlatLaw.lean:100`), with `meanWidth_triangle` for three sites (EG-n3) |
| VH1 | no polynomial-size degree-component border circuits for the square grid (line 29) | **not found** | composition: `grid_witness_of_flats` (`Hierarchy/FixedGridCircuit.lean:66`), hypothesis from `prime_flats` (VH-n1) |
| HC1 | Hamiltonian cycle and the permanent, one threshold per characteristic (line 35) | **not found** | `corollary12` (`Computability/VPVNP/Separation.lean:32`) (HC-n1) |
| PM1 | polynomial multiplication, $O_\varepsilon(n(1+\log n)^{1/2+\varepsilon})$ by integer circuits (line 47) | **not found** | `integralConvolutionBound` (`FiniteFourier/IntegralConvolutionTheorem.lean:31`) (PM-n1) |
| MD1 | division does not change the square exponent (line 69) | **not found** | `divisionOmega_square_eq_formalOmega` (`SpectralBooks/DivisionExponent.lean:82`) (MD-n1) |

Each file named in the last column is imported, directly or indirectly, by the solution module of a comparator of this family: `OAI.Hierarchy.Strict` (ArithmeticHierarchy) for all but `integralConvolutionBound`; `OAI.Computability.VPVNP.ClassSeparation` (VPVNP) also for `corollary12`; and `OAI.LinearAlgebra.FiniteFourier.Main` (ExactFourier) for `integralConvolutionBound`.

## What the rows say

**Proved in the solution modules: 6 of 6 (PM1 in part).** Each of the six sentences is proved in OpenAI's Lean folder, but none is a comparator statement, and the scope page's comparator table lists none of them. Two, HC1 and MD1, are stated by one theorem each. Two more rest on one theorem and one step of ours: for EG2 the three-site case joins two theorems by one rewrite, and for PM1 the bound is proved for integer programs while the step to every field is stated in Lean only for a fixed operand. The last two, EG1 and VH1, are not stated by any single theorem and follow from a composition of theorems that is our inference; the solution folder makes the same step inside another proof (`Hierarchy/SeparationFromFlats.lean:17-18`).

**Euclidean prices (EG1, EG-n1, EG-n2).** `prime_flats` gives spectral flats over each prime field in arbitrarily large dimensions; `all_dimensions` carries them to every field and every dimension, as a system of prices on $\mathbb R^d$ whose wire axiom makes two sites cost their distance. The page says Lean constructs these prices; the Lean statement gives their existence, and the paper proves its existence theorem by contradiction through a transfer from prime fields (`ports.tex` 4–15). In `CompanionGeometry.lean:30` a proof splits on whether such prices exist in every dimension; each case leads to one side of a disjunction, so that theorem does not itself say that they exist (row EG-n2).

**Mean width (EG2, EG-n3).** The law is stated on a convex chart of a CAT(0) space and needs a joint-convexity hypothesis, which the folder proves for every price system; the code thus says slightly more than the page, which lists it as an assumption.

**The square grid (VH1, VH-n1, VH-n2).** The composition step: `prime_flats` and `all_dimensions` give flats over the algebraic closure of the prime field; `allHomogeneousFlats_of_flats` (`Hierarchy/Homogenization.lean:86`) gives the hypothesis of `grid_witness_of_flats`, whose third conclusion is the claim. `separations_of_prime_flats` builds this hypothesis and keeps only the first two conclusions. Sibling theorems that state the same conclusion take `GraphBorderNecessity` or `LowDegreeGraphTheorem` as a hypothesis, which nothing in the folder proves; the route of VH-n1 does not use them.

**Polynomial multiplication (PM1, PM-n1).** The integer, division-free bound holds for every exponent above one half. The transfer to a field is stated in Lean for multiplication by a fixed polynomial; no theorem was found that carries the product of two variable polynomials to a field. Specializing an integer, division-free program to any field is a standard step, but it is not written in Lean in this form, so this part of the claim rests on a step of ours.

**Blind pass compared.** The blind pass gave all six claims the same verdict, not found among the comparator statements, and found the same theorems and the same two compositions. From it we took two points: that the joint-convexity hypothesis of EG2 is proved for every price system (row EG-n3), and that the transfer to a field in PM1 is stated only for a fixed operand (row PM-n1).

**Proof status (information only).** A text search of the 22,070 OAI modules imported by the files that hold the theorems above, with comments removed, found no `sorry`, `axiom`, `native_decide`, `implemented_by` or `extern`; the word `admit` occurs 173 times, only as the name of a bound variable, never as a tactic. Mathlib was not searched, and `#print axioms` was not run.

No row finds a text that states something different from the Lean code.

## Not evaluated

- Whether the proofs are correct, in Lean or in the papers.
- The results listed in the comparator table of `lean/docs/379.md` and the other sentences of the scope page, including the second sentence of line 69 and the unformalized results the page names.
- A comparison of OpenAI's Lean statements with other formalizations.
