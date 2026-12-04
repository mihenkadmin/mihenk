# task-004: scalars and readings in the "arithmetic matrix system"

**Type:** exposition fidelity (definitions). **Checked:** 2026-12-02. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım. **Layout:** format mihenk-v0, the first task in the new format.

**Changed in v0.1.3 (2026-12-03).** The table now has the reader columns of [schema/README.md](../../../../schema/README.md#reader-mode). The outline's definitions, which v0.1.2 gave in LaTeX in `statement_math`, are now summarized in `claim_text`. `reader_statement` was written anew from the code, with `reader_basis` and `reader_unfolds`. The locations, fingerprints and verdicts of the other rows are unchanged. Writing M3.1 from the code showed that its line (75) gives the complex scalars only, not the other two properties that Definition 3.1 asks for. The row was therefore split into three, so that the difference shows in the numbers: M3.1-a (scalars, line 75, `same`), M3.1-b (finite dimension, found at line 134 of the same file, `same`) and M3.1-c (non-zeroness, `not searched`).

## Why this task

A natural question about Definitions 3.1–3.5 below: must the vector spaces be complex vector spaces? Could they instead be defined over a number field, with the "readings" taken to be the p-adic embeddings of that field?

This task does not answer that mathematical question. It records what the Lean code does on exactly these points, so that the question can be discussed against the formal proof.

## Source

D. Rui, *Shorter (AI written) outline, following Rubinstein/Workbook*, G.R.H. Polymath Zulip, channel *overall structure*, message 644983541 (2026-12-01 07:31 UTC), Box 3a, Definitions 3.1–3.5:
https://rh-polymath.zulipchat.com/#narrow/channel/658828-overall-structure/topic/Shorter.20.28AI.20written.29.20outline.2C.20following.20Rubinstein.2FWorkbook/near/644983541

Zulip messages can be edited. This table is for the text as read on 2026-12-02.

## Target

Compact edition, `lsernau/grh-lean`, folder `grh-compact`, commit `72fead10`. The outline follows Rubinstein's outline of the compact edition. The original archive was not checked for this task.

## Result

| Number | Value |
|---|---|
| Check rows (statements) | 7 (5) |
| Coverage | 6/7 |
| Fidelity | 6/6 |
| Mismatches | 0 |
| Main-path share | n/a (compact edition) |

Verdicts: 3 `same`, 2 `equivalent`, 1 `special case`, 1 `not searched`. One more row is a note: `note: in code, not in text`.

| Row | Definition | Verdict | Where in the code |
|---|---|---|---|
| M3.1-a | 3.1: the spaces are complex vector spaces | same | `LevelForm`, LevelForms.lean:74–75 |
| M3.1-b | 3.1: the spaces are finite-dimensional | same | `FiniteDimensional` instance, LevelForms.lean:134 |
| M3.1-c | 3.1: the spaces are nonzero | not searched | — |
| M3.2 | 3.2: norm at σ ∈ Aut(ℂ) with a fixed rational matrix B | equivalent | `normSqAt`, LevelForms.lean:164 |
| M3.3 | 3.3: lifted covolume as a supremum over Aut(ℂ) | equivalent | `covolumeSq`, LevelForms.lean:206; required for every σ at LongForms.lean:14 |
| M3.4 | 3.4: p-adic reading = field isomorphism ℂ ≅ Q̄_p | same | `PrimePadicIso`, Heights.lean:17 |
| M3.5 | 3.5: integrality as a submodule over the ring integral at the reading | special case | `integralForms`, LevelForms.lean:186 |
| M3.N1 | (not in the outline) the product formula forms a number field | note | `HeightLe.nonneg`, Heights.lean:65–77 |

Paths: `LevelForms.lean` is `src/Lib/Adelic/CuspForms/LevelForms.lean`; `Heights.lean` is `src/New/Heights/Heights.lean`; `LongForms.lean` is `src/New/Endgame/LongForms.lean`.

## What the code does

- **Scalars.** The spaces of forms are complex vector spaces. `LevelForm` is the space of algebraic modular forms on a definite unitary group over a CM field; its elements take values in ℂ (row M3.1-a). Every such space is finite-dimensional over ℂ (LevelForms.lean:134, row M3.1-b).
- **Automorphisms of ℂ.** Norms and covolumes are taken after applying a field automorphism σ : ℂ ≃+* ℂ to the values (rows M3.2, M3.3). The covolume bound is required for every σ. To bound σ(det Gram), the code uses the bound at σ and at σ′ = c∘σ∘c, where c is complex conjugation (LevelForms.lean:166–169 and 219–223).
- **p-adic side.** Two different objects appear, and they should not be confused:
  - The readings are field isomorphisms `ℂ ≃+* PadicAlgCl l` (Heights.lean:17). `PadicAlgCl l` is Mathlib's `AlgebraicClosure ℚ_[l]`, an algebraic closure of ℚ_l, which is not complete.
  - Integrality is measured in `ℂ_[l]`, Mathlib's notation for `PadicComplex l`, the completion of `PadicAlgCl l`. A reading ι is turned into a ring homomorphism ℂ → ℂ_[l] by `complexToCp ι` (`src/Lib/ClassField/Places/UnramifiedCharacters.lean:44`). The integral forms are defined for any ring homomorphism ℂ → ℂ_[l] (`PadicPlace`, `src/Lib/General/Algebra/AdicRingHomExt.lean:87`), which is why row M3.5 is a special case.
- **Number field.** In the files read for this task, the code forms a number field in one place only: the product formula `HeightLe.nonneg` (row M3.N1). There it shows that one auxiliary number H is algebraic from its bounds at all readings at the prime 2 (`isAlgebraic_of_padic`, `src/Lib/CM/Genus/QuadraticZeta.lean:17`). It then forms ℚ(H) and extends each embedding of ℚ(H) to an isomorphism of ℂ with ℂ or with `PadicAlgCl l` (Heights.lean:67–76).

## Not evaluated

- Whether the whole system (spaces, maps and integrality modules) can be defined over a number field, with readings = p-adic embeddings of that field. The code does not settle this, either way.
- Which code spaces correspond to U, V and W, and how `integralForms` enters the twisted lifts.
- Whether, and where, the code shows that the spaces are nonzero (row M3.1-c). This needs a search of the whole compact edition, and first a map of which code spaces play the roles of U, V and W.
- Definitions 3.6 onward, and Boxes 1, 2 and 3b of the outline.

A mathematician's review of rows M3.2, M3.3 and M3.5 would be welcome; see CONTRIBUTING.md.
