# task-007: three blueprint nodes flagged by Riemann Statement a Day (two of three checked)

**Type:** exposition fidelity. **Checked:** 2026-12-06. Dates in this task, including `checked_on` in the table, are UTC days. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım. **Layout:** format mihenk-v0, with the reader columns. **Status: provisional.**

> **Provisional, not reviewed by a person.** The verdicts were reviewed only by two other chats of the same auditor. A mathematician's review is needed before they are cited, above all for the three `mismatch` rows (P3, P6, P8).
>
> **Same model family.** The readings that flagged these nodes were made by Claude Opus 5.5, and these rows were checked by Claude. Agreement between the two may reflect shared habits rather than independent confirmation.

## Why this task

[Riemann Statement a Day](https://github.com/riemannstatementaday/riemannstatementaday.github.io) (RSaD) publishes readings of blueprint statements against the Lean code. Its file `data/readings.json` (commit `00fdc162`, 25 November 2026) has 21 readings, all made by an AI (Claude Opus 5.5). Three of them did not end in "checked":

| Node | RSaD reading | Its verdict |
|---|---|---|
| `thm-grh-from-theta-integrals` | `claude-thm-grh-from-theta-integrals`, 2026-11-24 | concern |
| `rem-local-parameters-weak` | `claude-rem-local-parameters-weak`, 2026-11-24 | concern |
| `def-galois-reps-polarized` | `claude-def-galois-reps-polarized`, 2026-11-24 | wall (stopped before the end) |

The first flag is RSaD's. The blueprint's own list of points to check (`rem-points-to-check`) also lists the second and third nodes as points a reader should check first, while stating that its authors have not found an error in them. This task checks the second and third nodes against the code. The first is listed under "Not evaluated", with the reason.

## Source

The reading blueprint of L. Alpöge's proof, repository `chrisflav/riemann-blueprint`, commit `137d97602647e450901981a7decfb86ab3024a48` (21 November 2026, the latest commit when read on 2026-12-06). The repository has no licence file, so this task paraphrases the blueprint and links to it; it quotes at most a few words, where the exact wording matters.

- [`rem-local-parameters-weak`](https://github.com/chrisflav/riemann-blueprint/blob/137d97602647e450901981a7decfb86ab3024a48/blueprint/architecture/sec-outline-interfaces/def-local-parameters/rem-local-parameters-weak.md)
- [`def-galois-reps-polarized`](https://github.com/chrisflav/riemann-blueprint/blob/137d97602647e450901981a7decfb86ab3024a48/blueprint/architecture/sec-outline-interfaces/def-galois-reps-polarized.md)

Read for context only: `thm-grh-from-theta-integrals` and its proof file, `thm-grh-from-sha-bound`, `thm-grh-from-galois`, `def-sha-bound`, `def-nonvanishing-half-plane`, `thm-family-data-exists`, the section text of `sec-outline-chain`, `rem-points-to-check`, and the blueprint's tools `fix-spec-no-published-hypotheses.md` and `gen-facts.py`.

## Target

The original archive, `leanprover-community/riemann-hypothesis`, branch `original`, commit `40e56bab`. The blueprint pins commit `8c90877c`, which only adds `src/Challenge.lean`; every file read for this task has the same blob at both. Paths in `target_file` are relative to the archive's root. In the reader columns and comments, paths are relative to `src/Development/AutomorphicArithmetic/` unless they begin with `AbelianVarietyTheory/` (then `src/Development/`); a bare line number refers to the row's own file.

Rows ending in `-shore` point to Shore's dataset `rh-proof-dependencies` v0.2.1 (`decls.csv.gz`) and give the main-path share. From the archive this task uses declaration names, file paths, line numbers and fingerprints only; the `needle` of each row is a name on the target line, at most with its declaration keyword.

## Result

| Number | Value |
|---|---|
| Check rows (statements) | 10 (10) |
| Coverage | 10/10 |
| Fidelity | 7/10 |
| Mismatches | 3 |
| Main-path share | 10/10 |

| Row | Blueprint | Verdict | Where in the code |
|---|---|---|---|
| L1 | `rem-local-parameters-weak`: which representations are good | special case | `Foundations/LocalLanglands/IsRecTOfIsRec.lean:20` |
| L3 | `rem-local-parameters-weak`: full compatibility only for pinned-down parameters | equivalent | `Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean:29` |
| P1 | `def-galois-reps-polarized`: polarized pair | equivalent | `AbelianVarietyTheory/Definitions/GaloisGeometry/DualIsConjByOne.lean:53` |
| P2 | the existence of `r` | equivalent | `WeightsConjBis.lean:69` |
| P3 | Hodge–Tate weights | **mismatch** (corrected 2026-12-12) | `WeightsConjBis.lean:62` |
| P4 | `w ∤ l`: dimension | same | `WeightsConjBis.lean:27` |
| P5 | `w ∤ l`: abelian with `N = 0` | same | `WeightsConjBis.lean:29` |
| P6 | `w ∤ l`: the tame square-free case | **mismatch** | `WeightsConjBis.lean:31` |
| P7 | `w ∣ l`: unramified | same | `WeightsConjBis.lean:43` |
| P8 | `w ∣ l`: the tame or abelian case | **mismatch** | `WeightsConjBis.lean:48` |

Other rows: 11 basis rows, 1 note `in code, not in text` (P9), 3 notes `reading` (L2, L4, P11) and 1 note `citation` (P10).

## What the rows say

**L1–L4.** The remark describes the good representations more narrowly than the code: the code also counts twists of depth-zero representations by any character, and representations built from good cuspidal ones (`special case`). The remark's claim that the definition asks for full compatibility only at parameters that are pinned down holds (`equivalent`). Its last sentence, that the authors have not checked every use, concerns the blueprint's prose proofs and is not evaluated (L4).

**P1–P11.** In three clauses the blueprint states a condition that differs from the Lean definition:
- **P3**, the Hodge–Tate weights: the text states the weights of $r$ at every embedding; the code fixes the list and ties it to $r$ only at places above `l` where the local component is spherical, or in the tame square-free case at a large enough prime (`IsQpBig`) or the abelian case, with `N = 0` (corrected on 2026-12-12, see below).
- **P6**, away from `l`, tame square-free case: the text compares characteristic polynomials of Frobenius; the code compares them at Weil-group elements of degree 0, which are the inertia elements. The code also requires the completion to be `ℚ_g` with `n = 1` or `16n² < g`, and `N = 0` for the parameter.
- **P8**, above `l`, tame or abelian case: the text asks for the right Weil–Deligne representation; the code asks only the weak compatibility of P4–P6 (an isomorphism only in the abelian case).

The differences in P6 and P8 are present in the unweakened form `Row0` too, so the text's remark that compatibility is "weakened" does not cover them. That weakening itself is a size condition on the prime (`IsQpBig`), which the text never states (P9). RSaD's reading of this node suggested comparing the two forms; the comparison clause by clause is ours. None of the three differences affects the formal proof, which proves the definition as written in Lean. Whether the text's version follows from the published theorems it cites was not checked.

## Corrections after release, 2026-12-12

| Row | Old verdict | New verdict | Why |
|---|---|---|---|
| P3 | `equivalent` | `mismatch` (Confidence medium) | The fields `weights` and `weights_conj` (`WeightsConjBis.lean:60-63`) fix only the list HT. The list is tied to `r` only by `AboveB`: at spherical places (`crys`, `:43-46`) and in the tame square-free case at a large enough prime (`IsQpBig`) or the abelian case, with `N = 0` (`nice`, `:48-51`). Elsewhere above `l` the code says nothing about the Hodge–Tate weights of `r`. The text's sentence on the weights of `r` has no condition. |

Found by the blind pass of task-011, which made the same observation for the related Lean notion `IsGalUAlt`; checked by us and by our second chat in the archive (`40e56bab`). The row's first reading looked only at the two weight fields. Its location, fingerprint and `-shore` row are unchanged (the `-shore` row's verdict follows the row). Rows P7 and P8 already cover the conditions above `l` and are unchanged. The same difference, larger, is corrected in task-010 (rows CS2, PC2).

## Not evaluated

- **`thm-grh-from-theta-integrals`** (RSaD's first flag). The method question of hypotheses proved elsewhere is not settled: the archive's main theorems carry no hypotheses, so every hypothesis used on the way to them is proved somewhere in the archive, and a rule based only on the existence of a proof does not separate a reduction's inputs from its auxiliary facts. The node will be taken up later, with one of two approaches: a narrower rule (a hypothesis whose proof uses the open statements of the step above counts as a missing condition), or the blueprint's own writing rules (`fix-spec-no-published-hypotheses.md`, rules 1 and 2) together with a separate check row for the section's claim that this step needs Galois representations only for the cuspidal representations that occur in the families.
- The other nodes of the blueprint, including `def-local-parameters`, `thm-local-parameters-exist` and the two Galois nodes for cuspidal representations (`thm-galois-reps-csd-above-l`, `thm-galois-reps-polarized-cuspidal`).
- The construction of the system of local parameters (`Foundations/LocalLanglands/LocalCentralUnits/RecTExists.lean:20-66`).
- The blueprint's prose proofs (RSaD's open question in `rem-local-parameters-weak`).
- The side of the twist in the polarized-pair condition (P1): we did not open `CuspSub.twist` or `compNorm`; the verdict does not depend on it.
- Whether the text's versions of P6 and P8 follow from the published theorems the node cites.
- Later commits of the blueprint or of RSaD's readings.
