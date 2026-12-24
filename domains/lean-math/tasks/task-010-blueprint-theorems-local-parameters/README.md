# task-010: blueprint theorems around local parameters (first batch)

**Type:** exposition fidelity (theorem statements). **Checked:** 2026-12-12. Dates in this task, including `checked_on` in the table, are UTC days. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım; a first blind pass was made by a separate Claude agent. **Layout:** format mihenk-v0, with the reader columns. **Status: provisional.**

> **Provisional, not reviewed by a person.** The verdicts were reviewed only by other chats of the same auditor. A mathematician's review is needed before they are cited, above all for the ten `mismatch` rows.
>
> **Same model family.** The blind pass and the final rows were both made by Claude. Agreement between them may reflect shared habits rather than independent confirmation.

## Why this task

task-009 found that the blueprint's definition of local parameters states two laws more broadly than the Lean definition (task-009 rows LP6 and LP12). This task checks the five theorem nodes that use local parameters directly or through the Galois chain, in the order in which they build on each other: `thm-local-parameters-exist` → `thm-compatibility-depth-zero` → `thm-local-global-ramified` → `thm-galois-reps-csd-above-l` → `thm-galois-reps-polarized-cuspidal`. For each node we check the statement; separately, and without a score, we read the proof sketch and ask whether it uses the broader form of the definition.

## Source

The reading blueprint of L. Alpöge's proof, repository `chrisflav/riemann-blueprint`, commit `137d97602647e450901981a7decfb86ab3024a48` (21 November 2026, the latest commit when read on 2026-12-12). The repository has no licence file, so this task paraphrases the blueprint and links to it; it quotes at most a few words, apart from formulas and defined terms.

- [`thm-local-parameters-exist`](https://github.com/chrisflav/riemann-blueprint/blob/137d97602647e450901981a7decfb86ab3024a48/blueprint/architecture/sec-outline-interfaces/thm-local-parameters-exist.md) (provenance in the blueprint: new)
- [`thm-compatibility-depth-zero`](https://github.com/chrisflav/riemann-blueprint/blob/137d97602647e450901981a7decfb86ab3024a48/blueprint/chap-galois/sec-gal-ramified/thm-local-global-ramified/thm-compatibility-depth-zero/_section.md) (new)
- [`thm-local-global-ramified`](https://github.com/chrisflav/riemann-blueprint/blob/137d97602647e450901981a7decfb86ab3024a48/blueprint/chap-galois/sec-gal-ramified/thm-local-global-ramified/_section.md) (new)
- [`thm-galois-reps-csd-above-l`](https://github.com/chrisflav/riemann-blueprint/blob/137d97602647e450901981a7decfb86ab3024a48/blueprint/chap-galois/sec-gal-cuspidal/thm-galois-reps-csd-above-l/_section.md) (modified)
- [`thm-galois-reps-polarized-cuspidal`](https://github.com/chrisflav/riemann-blueprint/blob/137d97602647e450901981a7decfb86ab3024a48/blueprint/chap-galois/sec-gal-cuspidal/thm-galois-reps-csd-above-l/thm-galois-reps-polarized-cuspidal.md) (modified)

Each node's proof sketch (the `.proof.md` file next to it) was read for the notes marked "proof-sketch reading". Read for context only: `def-local-parameters` (task-009), `def-galois-reps-polarized` and `rem-local-parameters-weak` (task-007), and `thm-galois-reps-unramified-compatible`, whose conclusion is the hypothesis of `thm-local-global-ramified`.

## Target

The original archive, `leanprover-community/riemann-hypothesis`, branch `original`, commit `40e56bab`. The blueprint pins commit `8c90877c`. For the 31 Lean files cited in this task we checked that the blob at `8c90877c` (GitHub) equals our copy at `40e56bab` (line endings normalised). Paths in `target_file` are relative to the archive's root. In the reader columns and comments, paths are relative to `src/Development/`; a bare file name is the row's own target file or a file name that occurs only once in the archive, and a bare line number refers to the row's own file.

Rows ending in `-shore` point to Shore's dataset `rh-proof-dependencies` v0.2.1 (`decls.csv.gz`, source commit `8b83d5e7`) and give the main-path share. That the source commit has the same proof files as the archive is the statement of Shore's README, not our check. From the archive this task uses declaration names, file paths, line numbers and fingerprints only; the `needle` of each row is a name on the target line, at most with its declaration keyword.

## Method

1. **Blind pass.** A separate Claude agent was given only the five blueprint texts with their proof sketches, the four context texts, Lean files of the archive, and fixed instructions; it did not see our reading. Its own log lists the files it opened; it declares no other file and no web use. Its tool calls could not be inspected independently.
2. **Own pass.** Our rows were written without looking at the blind pass and then compared with it (below).
3. **Direction rule.** If the text asks for more than the code, the row is `mismatch`; if the code asks for more, the row is `special case` (METHOD.md, verdict table). A theorem whose hypothesis in the text is weaker than in the code asks for more.
4. **Statement and sketch.** Scored rows compare statements. Whether a proof sketch relies on the broader form of the definition (twists by $|\det|^s$ for complex $s$; the type law over local fields other than $\mathbb Q_g$) is a reading at the level of the sketch, recorded as `note: reading` with a comment that begins "proof-sketch reading:"; it is not scored. A node whose statement itself depends on the broader form gets a normal verdict (row LE1).
5. **Vacuity.** For each statement we asked whether it could be trivially true; one auxiliary Lean name is (CS-n1), and the statement it accompanies is carried by another name.

## Result

| Number | Value |
|---|---|
| Check rows (statements) | 18 (18) |
| Coverage | 18/18 |
| Fidelity | 8/18 |
| Mismatches | 10 |
| Main-path share | 18/18 |

Other rows: 18 `-shore` rows and 6 notes (`reading`, five of them proof-sketch readings). All 42 located rows pass the checker.

Where the ten mismatches come from:

- Fully inherited: LE1 (from task-009 rows LP1, LP6, LP12) and LG2 (from task-007 rows P6, P8).
- Partly inherited: CS2 (task-007 row P3 as corrected on 2026-12-12; the gap is larger here, because the weights are tied to $r$ only under NiceAlt), CS3 (task-007 row P6, with one new element: equality only for unramified parameters), PC2 (from CS2 of this task) and PC3 (from CS3 and CS4 of this task).
- New: DZ2, DZ3, CS4, CS5.

| Row | Blueprint | Verdict | Where in the code |
|---|---|---|---|
| LE1 | `thm-local-parameters-exist`: a system exists | **mismatch** | `…/LocalLanglands/LocalCentralUnits/RecTExists.lean:20` |
| DZ1 | `thm-compatibility-depth-zero`: setting | same | `…/PAdicSplitting/LocalGlobalCompatAtIwahoriFixedPlaces.lean:16` |
| DZ2 | hypothesis at principal-series places | **mismatch** | `…/PAdicSplitting/LocalGlobalCompatAtIwahoriFixedOfUnlinked.lean:18` |
| DZ3 | place condition | **mismatch** | `LocalGlobalCompatAtIwahoriFixedPlaces.lean:21` |
| DZ4 | $N=0$ for the parameter | special case | `:23` |
| DZ5 | conclusion at $w\nmid l$ | equivalent | `:25` |
| DZ6 | conclusion at $w\mid l$ | special case | `:30` |
| DZ7 | the extension "on the way" | special case | `…/PAdicSplitting/InfLifts.lean:40` |
| LG1 | `thm-local-global-ramified`: hypothesis | equivalent | `…/IntegralStructures/Development.lean:24` |
| LG2 | conclusion, for every system | **mismatch** | `:24` |
| CS1 | `thm-galois-reps-csd-above-l`: setting | same | `…/ThirdPlaceSeries/WeightsConj.lean:55` |
| CS2 | Hodge–Tate weights | **mismatch** (corrected 2026-12-12) | `:37` |
| CS3 | compatibility at $w\nmid l$ | **mismatch** | `:36` |
| CS4 | conditions at $w\mid l$ | **mismatch** | `:27` |
| CS5 | abelian parameters above $l$ | **mismatch** | `:66` |
| PC1 | `thm-galois-reps-polarized-cuspidal`: setting | equivalent | `…/ThirdPlaceSeries/WeightsConj.lean:50` |
| PC2 | Hodge–Tate weights | **mismatch** (corrected 2026-12-12) | `:54` |
| PC3 | local properties | **mismatch** | `:54` |

The `…` shortens the path; the full paths are in the table.

## What the rows say

**Local parameters exist (LE1).** The text asserts a system with the blueprint's laws on every non-archimedean local field; the code proves existence for its own, narrower notion. This difference is a consequence of the definition difference in task-009 (rows LP1, LP6, LP12), not a separate new finding. As far as we know, existence in the broad sense holds by the standard local Langlands correspondence; the difference is only that the code does not prove it.

**Depth-zero places (DZ).** The statement matches the code except at two points. At principal-series places the text assumes only that $r$ is de Rham above $l$, while the code assumes full compatibility there (R1) and supplies it elsewhere in the archive, from the compatibility at unramified places (DZ2); the formal proof is complete, and the difference is in how the node states its hypothesis. And the text's condition on "segments of length at least 2" concerns segments, while the code's concerns cuspidal representations of $\GL_m$ with $m\ge2$ (DZ3); read with "length" as the degree, the two agree.

**Ramified places (LG)** and **conjugate self-dual and polarized cuspidal representations (CS, PC).** These nodes state their conclusions by reference to `def-galois-reps-polarized`. The code's conditions are weaker than that definition in the ways task-007 recorded (rows P6 and P8: inertia instead of Frobenius, and no full Weil–Deligne representation above $l$), and in three further ways in the code's own variant used here: the Hodge–Tate weights are tied to $r$ only where NiceAlt holds (CS2, PC2; corrected on 2026-12-12), equality is asked only for unramified parameters (CS3), and the conditions above $l$ hold only for tame parameters with $N=0$ (CS4, CS5). Where the text quantifies over all systems of local parameters, the code is more general (LG2, comment). The Lean names of `thm-galois-reps-csd-above-l` and `thm-galois-reps-polarized-cuspidal` are conditional statements; rows CS and PC compare only the content of their conclusions (CS-n1).

**Proof sketches.** None of the five sketches needs the broader form of the definition beyond what its own statement asks (row LE1). In particular, for `thm-compatibility-depth-zero` the only use of the type law we found on the code's path is over a field with a continuous isomorphism to $\mathbb Q_g$, and every twist has a real exponent (DZ-n1, with file names and line numbers). This is a reading of the sketches, not a check of the blueprint's prose proofs.

**Blind pass compared.** The blind pass split the five statements into 55 scored rows (13 `mismatch`) and wrote 17 notes. It found every difference above except the one on the Hodge–Tate weights (CS2, PC2), which it also rated `same`; that one was found by the blind pass of task-011 (see Corrections after release). We adopted its reading of DZ3, which we had first rated `equivalent`. Two of its mismatches we record as a note instead (CS-n1): the Lean names of `thm-galois-reps-csd-above-l` and `thm-galois-reps-polarized-cuspidal` are conditional, giving the conclusion from the Gelfand–Kazhdan theorem and an existence row. Whether these conditions are proved without hypotheses was not traced; this is the open method question recorded in task-007 (`thm-grh-from-theta-integrals`). The blind pass counted the conditional form as a mismatch; our rows compare only the content of the conclusions. For the sketch of `thm-compatibility-depth-zero` it found the same single use of the type law, over $\mathbb Q_g$, and only real twists. It called the sketch of `thm-local-parameters-exist` borderline, which matches row LE1.

Neither kind of difference affects the formal proof, which works with the statements as written in Lean.

## Corrections after release, 2026-12-12

| Row | Old verdict | New verdict | Why |
|---|---|---|---|
| CS2 | `same` | `mismatch` | The fields `weights` and `weights_conj` (`…/ThirdPlaceSeries/WeightsConj.lean:37-40`) fix only the list HT. The only field that ties HT to `r` is `jumps` of `LocalConditionsAbovePrime` (`:28-29`), and only where `NiceAlt` holds; `crys` (`:30`) states no weights. The text states the weights of `r` without a condition. |
| PC2 | `same` | `mismatch` | The same fields, through `CuspUAlt` (`:54`); inherited from CS2. |
| CS4 | `mismatch` | `mismatch` (unchanged) | Wording only: `reader_difference` said "crystalline at unramified places: same"; the code gives crystallinity at spherical places but no weights there (`:30`). |

Found by the blind pass of task-011 (row GP3 there, for the same Lean notion `IsGalUAlt`); checked by us and by our second chat in the archive (`40e56bab`). The first reading of CS2 and PC2 looked only at the two weight fields and relied on task-007 row P3, which is corrected on the same day. Locations, fingerprints and `-shore` rows are unchanged (the `-shore` rows' verdicts follow their rows).

## Not evaluated

- Nodes not in this batch, including other nodes that use local parameters. Some are the subject of other tasks (task-005, task-007, task-009); the rest wait until the v1 key opens on 15 January 2027 (first announced as 15 February 2027), so that this task gives no hint about the open test.
- The blueprint's prose proofs beyond the question in method item 4.
- The definitions not unfolded: AttC, FrobEig, algSat, IsConjDualBy, Inert, KOne, wdOf, wdAt (named in the rows where they occur).
- Later commits of the blueprint.
