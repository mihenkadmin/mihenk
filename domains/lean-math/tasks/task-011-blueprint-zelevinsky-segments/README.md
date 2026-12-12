# task-011: blueprint theorem on Zelevinsky's classification by segments

**Type:** exposition fidelity (theorem statement). **Checked:** 2026-12-12. Dates in this task, including `checked_on` in the table, are UTC days. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım; a first blind pass was made by a separate Claude agent. **Layout:** format mihenk-v0, with the reader columns. **Status: provisional.**

> **Provisional, not reviewed by a person.** The verdicts were reviewed only by other chats of the same auditor. A mathematician's review is needed before they are cited, above all for the four `mismatch` rows.
>
> **Same model family.** The blind pass and the final rows were both made by Claude. Agreement between them may reflect shared habits rather than independent confirmation.

## Why this task

The node `thm-zelevinsky-segments` is on the main path and names 23 Lean declarations, more than any node checked so far. It gathers the classification of representations of $p$-adic general linear groups by segments (five parts) and, at its end, a global statement on Galois representations of polarized pairs, which ties it to the nodes of task-007 and task-010.

## Source

The reading blueprint of L. Alpöge's proof, repository `chrisflav/riemann-blueprint`, commit `137d97602647e450901981a7decfb86ab3024a48` (21 November 2026, the latest commit when read on 2026-12-12). The repository has no licence file, so this task paraphrases the blueprint and links to it; it quotes at most a few words, apart from formulas and defined terms.

- [`thm-zelevinsky-segments`](https://github.com/chrisflav/riemann-blueprint/blob/137d97602647e450901981a7decfb86ab3024a48/blueprint/chap-literature/sec-lit-padic-reps/thm-zelevinsky-segments.md) (provenance in the blueprint: published), with its [proof sketch](https://github.com/chrisflav/riemann-blueprint/blob/137d97602647e450901981a7decfb86ab3024a48/blueprint/chap-literature/sec-lit-padic-reps/thm-zelevinsky-segments.proof.md), read for the notes marked "proof-sketch reading".

Read for context only: the section introduction `sec-lit-padic-reps`, `def-local-parameters` (task-009) and `def-galois-reps-polarized` (task-007).

## Target

The original archive, `leanprover-community/riemann-hypothesis`, branch `original`, commit `40e56bab`. The blueprint pins commit `8c90877c`. For the 31 Lean files read for this task we checked that the blob at `8c90877c` and at `40e56bab` (GitHub) equals our copy (line endings normalised). Paths in `target_file` are relative to the archive's root. In the reader columns and comments, paths are relative to `src/Development/`; a bare file name is the row's own target file or a file name that occurs only once in the archive, and a bare line number refers to the row's own file.

Rows ending in `-shore` point to Shore's dataset `rh-proof-dependencies` v0.2.1 (`decls.csv.gz`, source commit `8b83d5e7`) and give the main-path share. That the source commit has the same proof files as the archive is the statement of Shore's README, not our check. From the archive this task uses declaration names, file paths, line numbers and fingerprints only; the `needle` of each row is a name or short expression on the target line.

## Method

1. **Blind pass.** A separate Claude agent was given only the node text with its proof sketch, three context texts, 31 Lean files of the archive, and fixed instructions; it did not see our reading. Its own log lists the files it opened; it declares no other file and no web use. Its tool calls could not be inspected independently. Its summary file was saved by us from its report, because its own write of that file was refused by the tool environment; the text is unchanged.
2. **Own pass.** Our rows were written without looking at the blind pass and then compared with it (below).
3. **Direction rule.** If the text asks for more than the code, the row is `mismatch`; if the code asks for less (fewer hypotheses), the row is `special case` (METHOD.md, verdict table).
4. **Terms the code pins down.** Where the text uses one term for an object the code defines in two ways, the rows say which object each Lean statement uses (note ZS-n1).
5. **Conditional statements.** Whether a statement is proved without hypotheses is said only when a declaration that proves it can be named (notes ZS-n2, GP-n1). We do not infer that a hypothesis is proved elsewhere because the statement is on the main path.

## Result

| Number | Value |
|---|---|
| Check rows (statements) | 12 (12) |
| Coverage | 12/12 |
| Fidelity | 8/12 |
| Mismatches | 4 |
| Main-path share | 12/12 |

Other rows: 12 `-shore` rows and 5 notes (four `reading`, two of which contain a proof-sketch reading (ZS-n3, GP-n1), and one `citation`). All 29 located rows pass the checker.

Where the four mismatches come from:

- Partly inherited: GP3 (task-010 rows CS3 and CS4, with one new element: the Hodge–Tate weights are tied to $r$ only under NiceAlt).
- New: ZS5, ZS8 (both raised by the blind pass) and GP1.

| Row | Blueprint | Verdict | Where in the code |
|---|---|---|---|
| ZS0 | setting: segments | equivalent | `…/TwistedTraceFormula/ExistsCellOfIsSubquotient.lean:110` |
| ZS1 | part 1: square-integrable up to a twist | equivalent | `…/GaloisGeometry₂/EssSquareIntegrableSegments.lean:10` |
| ZS2 | part 2: unique subrepresentation, Jacquet module | special case | `…/TwistedTraceFormula/SegmentRepresentation.lean:15` |
| ZS3 | part 3: every representation has a multisegment | same | `…/GaloisCohomology₂/LanglandsExhaustionGL.lean:10` |
| ZS4 | part 3: the multisegment is unique | equivalent (inside another statement) | `…/GaloisCohomology₂/LanglandsMultisegments.lean:12` |
| ZS5 | part 3: cosocle of products of standard modules | **mismatch** | `…/GaloisCohomology₂/StandardCosocleGL.lean:10` |
| ZS6 | part 3: subquotient of the product | equivalent (inside another statement) | `LanglandsMultisegments.lean:14` |
| ZS7 | part 4: generic representations | same | `…/GaloisCohomology₂/GenericUnlinkedGL.lean:10` |
| ZS8 | part 5: Grothendieck ring | **mismatch** | `…/TwistedTraceFormula/GrothendieckRingPolynomial.lean:10` |
| GP1 | global statement: hypotheses | **mismatch** | `…/ThirdPlaceSeries/WeightsConj.lean:48` |
| GP2 | conclusion: continuous, semisimple | same | `…/ThirdPlaceSeries/WeightsConj.lean:49` |
| GP3 | conclusion: weights and local properties | **mismatch** | `…/ThirdPlaceSeries/WeightsConj.lean:49` |

The `…` shortens the path; the full paths are in the table.

## What the rows say

**Parts 1–5 (ZS).** The code states each part, mostly in the same form. Two statements, part 2 and part 5, do not assume characteristic zero, so the code is more general there (ZS2, and the comment of ZS8). The text uses one term, "segment representation", for the representation attached to a segment; the code uses two different representations: the irreducible cosocle of the product of the segment's terms in parts 1, 3 and 4, and the irreducible subrepresentation of that product in parts 2 and 5 (note ZS-n1). Read with the text's term as in parts 1 and 4, part 5 speaks of other generators than the code does (ZS8). In part 3 the text speaks of a product of standard modules, the code of one standard module (ZS5); read as "the standard module", the two agree.

**Global statement (GP).** The code's hypothesis includes a sign condition at the real places that the text does not state; the text's next sentence calls the pairs polarized, which may be meant to include it (GP1). The conclusion is continuous and semisimple, as stated (GP2). For the properties the text takes from `def-galois-reps-polarized`, the code's conditions are weaker, as task-010 recorded for the same Lean notion (rows CS3, CS4), and in one further way: the list of Hodge–Tate weights is tied to $r$ only at places where NiceAlt holds (GP3). The same holds for the Lean notion that task-010 rows CS2 and PC2 compared and rated `same`; those two rows are being re-checked, and any correction will be made in a separate change with a note in task-010. The Lean statement of the global part is conditional: `field_of_starFull_alt` gives it from the existence row `One.M.Row` (note GP-n1); whether that row is proved without hypotheses was not traced, as in task-007 and task-010.

**Proof sketch.** For parts 1–5 the code follows the route the sketch names, through the geometric lemma and Bernstein–Zelevinsky finiteness (ZS-n3); the Borel–Casselman isomorphism is not named in the proofs we read. Henniart's local converse theorem, which the sketch names for the global statement, appears in the code only as an argument that the proof does not use (GP-n1).

**Blind pass compared.** The blind pass split the node into 19 scored rows (2 `same`, 6 `equivalent`, 2 `equivalent (inside another statement)`, 3 `special case`, 6 `mismatch`) and wrote 35 notes. It found every difference above, and three that we first rated otherwise; we adopted its readings of part 3 (ZS5, which we had rated `equivalent`) and of part 5 (ZS8, which we had rated `special case`), and its point on the weights (GP3). Where we differ: it counted the two meanings of "segment representation" also as a mismatch of the setting; we record them as note ZS-n1 and score them where they change a claim (ZS8). It counted as a separate mismatch that the code's multiplicativity in part 5 is stated for every proof that the product has finite length, without saying that induction preserves finite length; we record this in the comment of ZS8. Its reading of the direction of the polarization (the twist on the other side) agrees with task-007 row P1, and like us it rated it `equivalent`. On vacuity and on the proof sketch its findings match ours.

Neither kind of difference affects the formal proof, which works with the statements as written in Lean.

## Not evaluated

- Other nodes of the section `sec-lit-padic-reps`, and the nodes the proof sketch uses.
- The blueprint's prose proof beyond the notes marked "proof-sketch reading".
- The definitions not unfolded: IsSmooth, Jacquet, TwJacquet, nabs, stdBlocks, compNorm, Paired, CuspSub.twist, infChar, IsJumpsAt, IsCrysAt, IsdRAt, wdOf (named in the rows where they matter).
- Whether `One.M.Row` is proved without hypotheses (task-007, open method question).
- Later commits of the blueprint.
