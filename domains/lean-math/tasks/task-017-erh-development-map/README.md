# task-017: two Lean developments of the extended Riemann hypothesis, step by step

**Type:** development map (two formal developments of the same result, compared step by step; see [METHOD.md](../../../../METHOD.md) §3, "Development maps"). **Checked:** 2026-12-20. Dates in this task, including `checked_on` in the table, are UTC days. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım; a first blind pass was made by a separate Claude agent.

> **This task does not judge any proof.** It says nothing about whether the proofs are correct, in either development. It also does not say whether the two are "the same proof". For each selected statement it gives the counterpart in the other development, if there is one, and how the two statements compare.
>
> **Provisional, not reviewed by a person.** The rows were reviewed only by other chats of the same auditor. A mathematician's review is needed before they are cited, above all for the rows marked "Confidence low" or "Confidence medium".
>
> **Same model family.** The blind pass and the final rows were both made by Claude. Agreement between them may reflect shared habits rather than independent confirmation.
>
> **Conflict of interest.** The AI used to prepare this comparison is made by the company whose model was used to obtain the original proof. One of the two developments compared is published under that company's copyright. Every row gives the file and line it rests on, so that it can be checked without trusting the auditor.

**Only one side is checked by the scripts.** The checker confirms the locations in the original (the target). The locations in abc-lean (column `source_location`) were checked by hand at `6b1a33c1` and are not re-checked by the scripts in this round.

## Scope

Two Lean developments prove the extended Riemann hypothesis (ERH) for Dedekind zeta functions:

- the **original**: project `14-l-function-zeros` of the readable edition of the Alpöge–Anonymous–Claude release, `AndrewVSutherland/alpoge-anon-claude`;
- **abc-lean**: `lsernau/abc-lean`, a later development that describes itself as a readable rewriting of the release's proofs, and that the README of `alpoge-anon-claude` (line 37, at `d4095ec`) calls a shorter rewriting of them; it also proves abc, Vojta and other theorems in the same tree.

The task compares the two along the path to ERH. The rows go from abc-lean (the source) to the original (the target). The selection was fixed before the comparison, by these rules:

- **(a) Final statements** (abc-lean): the five theorems of `src/Theorems/Riemann.lean`.
- **(b) Steps** (abc-lean): the main theorem of each step file that abc-lean's README lists for the Riemann hypothesis (steps 1–5, 6(a) and 7; README line 124): seven statements.
- **(c) The final chain** (abc-lean): `NumberField.riemannHypothesis` and the declarations named in its proof body, without the embedding lemma `exists_isGalois_isSquare` (an embedding step, not a step of the chain): four statements.
- **Original side:** the published statement (`statements/ExtendedRiemannHypothesis.lean`), the theorem of the proof file, and two levels of the original's chain starting from the body of `extendedRiemannHypothesis` (`ArtinHolomorphy/ExtendedRiemannHypothesis.lean:11`): ten declarations.

Each abc-lean statement has at least one row. An original declaration of the selection whose counterpart is an abc-lean statement of the selection (`same`, `equivalent` or `stronger in …`) is on that statement's row, with sub-rows `-a`, `-b`, … when there are several (A4-a to A4-c). The other six have rows of their own (O4, O5, O7, O8, O9, O10); their source is the abc-lean declaration that plays the same part, found by search inside or outside the selection.

## Why this task

Earlier tasks compared texts with Lean statements. Here both sides are Lean statements, written at different times for the same result. abc-lean's README credits the release with its theorems, its central idea and its sequence of steps, and says that some of its own statements are shorter than the release's, with side clauses dropped and some constants weakened. A reader who wants to move between the two needs to know which statement of one plays which part in the other, and where the statements differ. A development map records this, row by row, with the locations checked.

## Source

Repository `lsernau/abc-lean`, commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` (18 December 2026, 20:35 UTC; the repository's only commit), read on 2026-12-20. Lean v4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Apache License 2.0; copyright Anthropic, PBC (its `NOTICE`). Its README attributes the proof to Alpöge et al., with Claude, and the simplification to Luke Sernau, with Claude. Statements are described in our own words.

| Group | Rows | File | Line | Declaration |
|---|---|---|---|---|
| (a) | A1 | `src/Theorems/Riemann.lean` | 21 | `Theorems.riemannHypothesis` |
| (a) | A2 | `src/Theorems/Riemann.lean` | 32 | `Theorems.generalizedRiemannHypothesis` |
| (a) | A3 | `src/Theorems/Riemann.lean` | 39 | `Theorems.extendedRiemannHypothesis` |
| (a) | A4-a, A4-b, A4-c | `src/Theorems/Riemann.lean` | 57 | `Theorems.extendedRiemannHypothesis_entire` |
| (a) | A5 | `src/Theorems/Riemann.lean` | 65 | `Theorems.exists_continuation_dedekindZeta` |
| (b) step 1 | S1 | `src/New/Seed/Main.lean` | 116 | `PlaneNet.hasNonTreeFunctional` |
| (b) step 2 | S2 | `src/New/Model/Geodesic/Main.lean` | 133 | `Tensor.exists_obeysLiouville` |
| (b) step 3 | S3 | `src/New/Model/Gaussian/Main.lean` | 134 | `LocalLogVolumeFamily.nonempty` |
| (b) step 4 | S4, and O10 | `src/New/Model/Adelic/Main.lean` | 83 | `AdelicModel.nonempty` |
| (b) step 5 | S5 | `src/New/ModP/SpectralMeasure/Main.lean` | 105 | `exists_spectralMeasure` |
| (b) step 6(a) | S6 | `src/New/Lift/FullNorm/Main.lean` | 476 | `HasFullNorm.reduce_digitPoint` |
| (b) step 7 | S7 | `src/New/Zeta/CastelnuovoSeveri.lean` | 111 | `ExplicitFormula.exists_castelnuovoSeveri` |
| (c) | C1 | `src/New/Zeta/RiemannHypothesis/ErrorTerms.lean` | 62 | `ExplicitFormula.exists_hasLadderBound` |
| (c) | C2 | `src/New/Zeta/RiemannHypothesis/ErrorTerms.lean` | 129 | `ExplicitFormula.HasLadderBound.hasOneSidedPrimeBound` |
| (c) | C3, and O9 | `src/New/Zeta/RiemannHypothesis/Main.lean` | 35 | `NumberField.riemannHypothesis` |
| (c) | C4 | `src/Lib/LFunction/Artin/OneSidedBound.lean` | 267 | `RiemannHypothesis.of_hasOneSidedPrimeBound` |
| found by search | O4, O7 | `src/Theorems/Bridge/CyclotomicZeta.lean` | 48 | `Bridge.re_eq_half_of_entireZeta_eq_zero` |
| found by search | O5, O8 | `src/Lib/LFunction/Dedekind/Completed.lean` | 122 | `dedekindXi` (with lines 127, 135, 141) |

## Target

Repository `AndrewVSutherland/alpoge-anon-claude`, commit `d4095ece07abc1a29b3b774a14932f72dc158b13` (committed 20 December 2026, 04:39 UTC), project `projects/14-l-function-zeros`: Lean v4.34.1, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`; 6,525 Lean files under `src/` (6,483 under `src/P/`). Apache License 2.0; its `NOTICE` names Levent Alpöge for the original source and Andrew V. Sutherland for the readable edition. Paths in `target_file` are relative to the repository root.

| Declaration of the selection | File (under `projects/14-l-function-zeros/src/` unless stated) | Line | Rows |
|---|---|---|---|
| the published statement `ExtendedRiemannHypothesis.Statement` | `statements/ExtendedRiemannHypothesis.lean` (repository root) | 8 | A3, A4-a, A5 |
| `theoremProved` | `Statements/ExtendedRiemannHypothesisProvedB.lean` | 10 | A4-b |
| `extendedRiemannHypothesis` (root of the chain) | `P/ArtinLFunctions/ArtinHolomorphy/ExtendedRiemannHypothesis.lean` | 11 | A4-c |
| `extendedRiemannHypothesis_2` (level 1) | `P/ArtinLFunctions/GaloisRepresentations/ExtendedRiemannHypothesis.lean` | 72 | O4 |
| `discrIdentity` (level 1) | `P/ArtinLFunctions/ArtinHolomorphy/Deduction.lean` | 36 | O5 |
| `all_regularizedZeta_zeroFree_rightOfHalf` (level 1) | `P/GaloisGaussianGeometry/BaseGeometryExistence/GaloisPrimeEstimateInputs.lean` | 17 | C3 |
| `extendedRiemannHypothesis` (level 2) | `P/ArtinLFunctions/GaloisRepresentations/ExtendedRiemannHypothesis2.lean` | 66 | O7 |
| `discrIdentity` (level 2) | `P/ClassFieldTheory/LSeriesContinuation/DiscrIdentity.lean` | 9 | O8 |
| `all_regularizedZeta_zeroFree_of_primeEstimateInputs` (level 2) | `P/GaloisPrimeEstimates/ArithmeticDegree/ArithDegree.lean` | 34 | O9 |
| `galoisPrimeEstimateInputs` (level 2) | `P/GaloisGaussianGeometry/BaseGeometryExistence/GaloisPrimeEstimateInputs.lean` | 13 | O10 |

The other target rows (A1, A2, S1–S7, C1, C2, C4) point to declarations found by search; each row names its file and line. The edition's README says that its machine-made names are labels, not descriptions; the counterparts were matched by their statements, not by their names. The targets of A1 and A2 are in files that the edition lists as imported by no proof file; its README says that the verification runs of project 14 compile them too (not checked here).

**Clone.** The 24 located rows need a clone next to the mihenk folder: `git clone https://github.com/AndrewVSutherland/alpoge-anon-claude alpoge-anon-claude`, then `git -C alpoge-anon-claude checkout d4095ece07abc1a29b3b774a14932f72dc158b13`. Without it they are UNVERIFIED. abc-lean is not needed by the checker; to read the source locations, clone `https://github.com/lsernau/abc-lean` at `6b1a33c1`.

**Main path: n/a.**

## Context

1. The published statement file `statements/ExtendedRiemannHypothesis.lean` (SHA-256 `babfb014…477f`) is the file of the same name in L. Alpöge's `statements_only.tar.gz` (SHA-256 `8320c39d…6796`), the archive of task-008.
2. Whether the release's archives of 12 December 2026 share code with the earlier RH/GRH archive of tasks 001–011 (`riemann-original`, `40e56bab`): not checked.
3. Which version of the release abc-lean was written from: its `NOTICE` points to the release's page without a version; not checked.
4. Mathlib: the two developments use different Mathlib commits; see Method.
5. None of the 12 edits that the edition lists in `edits/EDITS.md` (13 files; 26 copies in 10 projects under `edits/base/`) is in `14-l-function-zeros`.
6. abc-lean's `extendedRiemannHypothesis_entire` (line 57) and the published statement have the same text up to the name of the field (row A4-a).

## Method

A blind pass by a separate Claude agent, on a folder holding the original's project 14, the published statement, the edition's name lists and README, and abc-lean's sources; then our own pass, written to a file before the blind pass was read; then a comparison of the two, in which every difference was settled by reading the sources again. No Lean was built.

For each abc-lean statement: its content in our words, opening abc-lean's own definitions one level where needed; then a search of the whole original project for a declaration with the same content, or with the content of the same step, by result type, by the definitions in the signature, by the edition's 2,193 hand-written name descriptions (`names/renames.tsv`), and by reading the chain from the root down. For each original declaration of the selection, the same in the other direction, over abc-lean's whole `src/` folder (2,511 files). Each row writes its search.

Labels, as in METHOD.md §3: `same`, `equivalent`, `note: stronger in original`, `note: stronger in abc-lean`, `note: same step, stated differently`, `note: only in one side (i)` and `(ii)`. None is scored; a development map has no coverage or fidelity.

**Mathlib.** Mathlib definitions are compared by their text in both commits, starting from the constants named in each mapped statement: each is opened at least one level below, and further down until the data fields are identical in both commits; the depth reached is written in each row. The same text in both: `NumberField.dedekindZeta`, `LSeries`, `LSeries.term`, `NumberField.RingOfIntegers`, `Submodule.cardQuot`; `RiemannHypothesis`, `riemannZeta`, `hurwitzZetaEven`, `completedHurwitzZetaEven`, `hurwitzEvenFEPair`; `DirichletCharacter.LFunction`, `ZMod.LFunction`, `hurwitzZeta`, `hurwitzZetaOdd`, `completedHurwitzZetaOdd`. `hurwitzOddFEPair` differs only in the tactic of one proof field. `Ideal.absNorm`, one level below `NumberField.dedekindZeta`, differs: at `d13f23b7` (`Mathlib/RingTheory/Ideal/Norm/AbsNorm.lean:258`) it is defined for infinite rings only, as `Submodule.cardQuot`; at `fc4f59e5` (`AbsNorm.lean:261`) it is defined without that hypothesis and gives the zero ideal the norm 0 by a separate case. The ring of integers of a number field is infinite, and there the older definition also gives the zero ideal the norm 0 (`Submodule.cardQuot_bot`, `AbsNorm.lean:70` at `d13f23b7`, `:74` at `fc4f59e5`); so on it the two definitions give the same values (our reading). Every row in which at least one of the two statements rests on `NumberField.dedekindZeta` writes this step in the same words, and none of these rows is `same`.

## Result

| Label | Rows | Which |
|---|---|---|
| `same` | 2 | A1, A2 |
| `equivalent` | 6 | A4-a, A4-b, A4-c, C3, O5, O8 |
| `note: stronger in original` | 2 | A3, A5 |
| `note: stronger in abc-lean` | 0 | |
| `note: same step, stated differently` | 14 | S1, S2, S3, S4, S5, S6, S7, C1, C2, C4, O4, O7, O9, O10 |
| `note: only in one side (i)` | 0 | |
| `note: only in one side (ii)` | 0 | |
| All rows | 24 | all with a location in the original |

| Group | Rows | `same` | `equivalent` | `stronger in original` | `same step, stated differently` | `only in one side (ii)` |
|---|---|---|---|---|---|---|
| (a) final statements | 7 | 2 | 3 | 2 | 0 | 0 |
| (b) steps 1–5, 6(a), 7 | 7 | 0 | 0 | 0 | 7 | 0 |
| (c) the final chain | 4 | 0 | 1 | 0 | 3 | 0 |
| original declarations on rows of their own | 6 | 0 | 2 | 0 | 4 | 0 |

Rows A4-a to A4-c (abc-lean's line 57 against the published statement, the proof file's theorem and the root of the original's chain) are `equivalent`, not `same`, only because of the change of definition of `Ideal.absNorm` between the two Mathlib versions (see Method); no other difference of content was found between these statements. The counts describe the 24 rows of this selection only. They say nothing about whether the proofs are correct, and no row says whether the two developments are the same proof. All 24 rows pass the checker when the clone of `alpoge-anon-claude` is present.

## What the rows say

**The final statements.** abc-lean states Mathlib's Riemann hypothesis and the generalized Riemann hypothesis for Dirichlet L-functions as the original does (A1, A2). Its line 57 has the text of the published ERH statement (A4-a to A4-c). Its line 39 is a strip form, and its line 65 gives only the continuation of $\zeta_K$; at both places the published statement says more (A3, A5).

**The steps.** For step 1 both developments state the same four-point inequality, $\max(d_{01}+d_{23},d_{03}+d_{12})<d_{02}+d_{13}$, for functionals of different kinds (S1). For steps 2–7 the map finds in the original a statement that plays the same part, stated differently: a Liouville certificate on the plane, a Gaussian model with defects at the primes, an arithmetic geometry with its degree, a system of digit rules weighted with the measure $d\mu/\mu$ and the number of digits, an approximate lift of digit filtrations at the primes of a finite set outside a set of small weight, and a bound on Frobenius-weighted prime sums from the construction (S2–S7).

**The final chain.** The two chains run in parallel: step 7 restated as a bound on prime errors (C1), the bound put into the form the deduction takes (C2), and the deduction, field by field, that upper bounds on prime counts by Frobenius class suffice (C4). The statements differ at each link. abc-lean's `NumberField.riemannHypothesis` speaks of the zeros of the completed function and the original's statement of a zero-free region to the right of 1/2; they are `equivalent` once Hecke's theorem is used, which both developments prove (C3, O5, O8). The original applies the functional equation in a step of its own (O4, O7); abc-lean applies it inside C4.

**Base field and packaging.** abc-lean builds its model over every number field. The original builds it over $\mathbb Q$, passes to a Galois field by restriction of scalars, and gathers its construction into one hypothesis bundle that its zero-free theorem takes as input (S4, O9, O10).

**Blind pass compared.** The blind pass gave 22 rows (it kept the published statement, the proof file's theorem and the root of the chain on one row for line 57). Its labels agree with the final rows except for line 57, which it marked `same`; it had not compared the Mathlib definitions. Apart from the Mathlib step of rows A4-a to A4-c, our own first pass differed from the final rows in nine places. After reading the sources again, the final rows take the blind pass's counterparts for step 1 (the four-point inequality `MaxCondition_2`, which our pass had placed one step earlier), step 5 (the digit-rule system with the measure $d\mu/\mu$, one of three declarations the blind pass named), step 7 (`oneLePrimes`, which our pass had not found), C1 and C2 (each one step further along the original's chain than our pass had placed it), and A5 (the published statement); its labels for C3 (`equivalent`; ours: `note: stronger in abc-lean`) and O10 (`note: same step, stated differently`; ours: `note: only in one side (i)`); and its separate row for O8. Where the blind pass named several declarations, the row takes one as target and names the others in its comment. **Third reading.** Rows S5, S6 and S7 were read a third time, by a separate agent that saw neither our rows nor the first blind pass. For S7 it agreed. For S5 it chose another declaration of the same step (the spectral representation, measurableSetEqIoc); after reading the three again we kept the digit-rule system, for the reasons written in the row, and lowered its confidence to low. For S6 it found a counterpart that the first two readings had not found (coefficientNormInProof_9, an approximate lift outside a set of primes of small weight); we read it again and took it, so S6 changed from `note: only in one side (ii)` to `note: same step, stated differently`, with confidence low. Rows S5, S6 and S7 were thus read three times; the other 21 rows twice.

## Not evaluated

- Whether either proof is correct, and whether the two are the same proof.
- abc-lean's other theorems (abc, Vojta and the rest) and the steps it uses only for them.
- The original's other projects, and its declarations outside the selection, except where a row names them.
- Mathlib definitions below those listed under Method, and the other Mathlib constants of the statements.
- Whether the files the edition lists as imported by no proof file compile; the questions of Context items 2 and 3.
