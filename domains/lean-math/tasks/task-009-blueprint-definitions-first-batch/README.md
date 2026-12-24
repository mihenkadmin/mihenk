# task-009: blueprint definitions, first batch (three definitions)

**Type:** exposition fidelity (definitions). **Checked:** 2026-12-12. Dates in this task, including `checked_on` in the table, are UTC days. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım; a first blind pass was made by a separate Claude agent. **Layout:** format mihenk-v0, with the reader columns. **Status: provisional.**

> **Provisional, not reviewed by a person.** The verdicts were reviewed only by other chats of the same auditor. A mathematician's review is needed before they are cited, above all for the two `mismatch` rows (LP6, LP12).
>
> **Same model family.** The blind pass and the final rows were both made by Claude. Agreement between them may reflect shared habits rather than independent confirmation.

## Why this task

The reading blueprint `chrisflav/riemann-blueprint` describes L. Alpöge's proof in 416 statement nodes. task-007 checked two of them. This task starts a scan of the blueprint, beginning with definitions, because the other statements are written in their terms. The first batch is three definitions that are on the main path of the proof.

## Source

The reading blueprint of L. Alpöge's proof, repository `chrisflav/riemann-blueprint`, commit `137d97602647e450901981a7decfb86ab3024a48` (21 November 2026, the latest commit when read on 2026-12-11). The repository has no licence file, so this task paraphrases the blueprint and links to it; it quotes at most a few words, apart from formulas and defined terms.

- [`def-local-parameters`](https://github.com/chrisflav/riemann-blueprint/blob/137d97602647e450901981a7decfb86ab3024a48/blueprint/architecture/sec-outline-interfaces/def-local-parameters/_section.md) (provenance in the blueprint: modified)
- [`def-chebyshev-weighted`](https://github.com/chrisflav/riemann-blueprint/blob/137d97602647e450901981a7decfb86ab3024a48/blueprint/chap-zero-free/sec-zf-windows/def-chebyshev-weighted.md) (new)
- [`def-zero-free-primitive`](https://github.com/chrisflav/riemann-blueprint/blob/137d97602647e450901981a7decfb86ab3024a48/blueprint/chap-zero-free/sec-zf-windows/def-zero-free-primitive.md) (published)

Read for context only: `rem-local-parameters-weak` (the blueprint's description of "good" representations, checked in task-007).

**Size of the blueprint.** At this commit we count 416 statement nodes: 281 theorems, 66 lemmas, 32 propositions, 24 definitions, 12 remarks and 1 corollary (404 without the remarks). The blueprint's README says 461 statements; that number was written at commit `9dfd606a` (21 November 2026), where the same count without remarks gives 461, and was not updated after the later commits that added and merged nodes. We use 416 because we count the files of the commit we pin.

## Target

The original archive, `leanprover-community/riemann-hypothesis`, branch `original`, commit `40e56bab`. The blueprint pins commit `8c90877c`. For the 20 Lean files read for this task we checked that the blob at `8c90877c` (GitHub) equals our copy at `40e56bab` (line endings normalised); for the rest of the archive we rely on task-007's comparison and on the statement in the README of Shore's dataset `rh-proof-dependencies` v0.2.1 that its source commit `8b83d5e7` has the same proof files as the archive. That statement is Shore's, not our check. Paths in `target_file` are relative to the archive's root. In the reader columns and comments, paths are relative to `src/Development/AbelianVarietyTheory/` (`Definitions/`, `PublishedTheorems/`, `Proofs/`) unless they begin with `src/`; a bare file name is the row's own target file or a name that occurs only once in the archive; a bare line number refers to the row's own file.

Rows ending in `-shore` point to Shore's dataset (`decls.csv.gz`) and give the main-path share. From the archive this task uses declaration names, file paths, line numbers and fingerprints only; the `needle` of each row is a name on the target line, at most with its declaration keyword. Two rows cite Mathlib at the archive's pin `0df444a3` in their comments only.

## Method

1. **Blind pass.** A separate Claude agent was given only the three blueprint texts, the context remark, the 20 Lean files and three Mathlib files, and fixed instructions; it did not see our reading. Its own log lists the files it opened; it declares no other file and no web use. Its tool calls could not be inspected independently.
2. **Own pass.** Our rows were written without looking at the blind pass and then compared with it (below).
3. **Direction rule.** If the text asks for more than the code, the row is `mismatch`; if the code asks for more, the text's statement is a special case of the code's and the row is `special case` (METHOD.md, verdict table). METHOD.md has no rule for a definition that the code makes only on a smaller class of objects, with the same laws there; we extend the rule and label it `special case` as well. Only LP1 uses this extension (the code defines local parameters only for completions of number fields).
4. **Vacuity.** For each definition we asked whether it could be empty or trivially true; none is (comments of LP1, CW3, ZF2).

## Result

| Number | Value |
|---|---|
| Check rows (statements) | 17 (17) |
| Coverage | 17/17 |
| Fidelity | 15/17 |
| Mismatches | 2 |
| Main-path share | 17/17 |

Other rows: 17 `-shore` rows and 5 notes (2 `in code, not in text`, 2 `reading`, 1 `citation`). All 39 located rows pass the checker.

| Row | Blueprint | Verdict | Where in the code |
|---|---|---|---|
| LP1 | `def-local-parameters`: setting | special case | `src/Development/AutomorphicArithmetic/Foundations/LocalLanglands/IsRecTOfIsRec.lean:76` |
| LP2–LP5 | dimension; characters; segments; cuspidal to irreducible | same | `:57`, `:58`, `:59`, `:61` |
| LP6 | twist by $\lvert\det\rvert^s$ | **mismatch** | `:62` |
| LP7–LP9, LP11 | good representations: twists, central characters, contragredients, depth zero | same | `:65`, `:66`, `:68`, `:71` |
| LP10 | good representations: injectivity | special case | `:70` |
| LP12 | the type law for depth-zero cuspidal representations | **mismatch** | `:35` |
| CW1–CW3 | `def-chebyshev-weighted`: $G_z$, $g_\chi$, $G_m$ | same | `StatementOC.lean:13`, `src/Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/Analytic.lean:23`, `ExplicitFormulaErrorOfHostConditions.lean:38` |
| ZF1–ZF2 | `def-zero-free-primitive`: the property; the trivial character at $s=1$ | same | `ExplicitFormulaErrorOfHostConditions.lean:18`, `PrimePairSizeCondition.lean:19` |

## What the rows say

**Local parameters (LP).** The code defines the notion only for completions of number fields at finite places, and its Weil–Deligne representations are Frobenius-semisimple (LP1, `special case`). Most laws match the text. Two do not:
- **LP12**, the type law: the code asks it only when the local field is $\mathbb Q_g$ itself; the text states it for every non-archimedean local field.
- **LP6**, the twist law: the code asks it for real $s$; the text sets no limit, and the usual statement is for all complex $s$.

The code also asks one law the text does not mention (LP-n1, for every representation), and the text uses "good" without defining it (LP-n3; task-007, row L1).

Neither difference affects the formal proof, which works with the definition as written in Lean. Whether the blueprint's other nodes rely on the text's stronger form was not checked.

**Weighted Chebyshev function (CW)** and **zero-freeness for primitive characters (ZF)**: the text matches the code. The general $G_m$ in the code allows one exceptional character with weight 1, which the text, describing the cyclic case the node names, does not mention (CW-n1).

**Blind pass compared.** The blind pass found both mismatches. It also counted as a mismatch that the text leaves the element $z$ of the type law unexplained; we count that as a point of reading (comment of LP12), because the two agree under the standard reading. It rated some of our `same` rows `equivalent`; no verdict moved between the scored and the mismatch classes except LP6, which we adopted from the blind pass.

## Not evaluated

- The other 21 definitions of the blueprint. Some are the subject of other tasks (task-005, task-007); the rest wait until the v1 key opens on 15 January 2027 (first announced as 15 February 2027), so that this task gives no hint about the open test.
- Theorems, lemmas and propositions; the blueprint's prose proofs.
- Whether `IsLocalArtin` pins down a unique map (it refers to `IsGlobalArtin`, not opened), and the finite-group definitions behind the Green character (`GLq.IsCusp`, `Gn`, `Mt`, not opened).
- Later commits of the blueprint.
