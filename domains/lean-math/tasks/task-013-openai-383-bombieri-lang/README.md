# task-013: OpenAI's family 383, part 1: strong Bombieri–Lang, the height bound off the exceptional locus, geometric Lang, curves

**Type:** statement fidelity (texts that describe a Lean formalization, against its comparator statements). **Checked:** 2026-12-12. Dates in this task, including `checked_on` in the table, are UTC days. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım; a first blind pass was made by a separate Claude agent. **Layout:** format mihenk-v0, with the reader columns. **Status: provisional.**

> **Provisional, not reviewed by a person.** The verdicts were reviewed only by other chats of the same auditor. A mathematician's review is needed before they are cited, above all for the two `not found` rows and the `special case` row.
>
> **Same model family.** The blind pass and the final rows were both made by Claude. Agreement between them may reflect shared habits rather than independent confirmation.
>
> **Conflict of interest.** The audited work is OpenAI's. The auditor, Claude, is a model of Anthropic, a competitor of OpenAI. Every verdict is given with the file and line it rests on, so that it can be checked without trusting the auditor.

**Scope.** This task asks only whether each text says the same thing as the Lean statement it describes. It says nothing about whether the proofs, in Lean or in the papers, are correct.

## Why this task

Result family 383 of OpenAI's release of 12 December 2026 in `openai/math` ("Diophantine problems") has three papers and fourteen comparator statements in seven files. It is checked in parts. This first part takes the statements on strong Bombieri–Lang and on the height bound off the geometric exceptional locus, with two claims that sit next to them in the texts: Lang's geometric conjecture, and a bound on the number of rational points on curves of genus at least two. On the last point the catalogue entry, which attributes the bound to the papers, and the scope page, which says Lean does not give it, read differently; this task records only what the comparator statements contain. Later parts are planned for the abc statements, Vojta's truncated height inequality and Zilber–Pink, each by separate decision.

## Source

Repository `openai/math`, commit `0a7d702ba75db81ba09de7600adeefcd637588c1` (12 December 2026), read on 2026-12-12, under the Apache License 2.0 (its `LICENSE`). We paraphrase the texts in our own words and quote at most a few words.

| Text | File | Blob |
|---|---|---|
| Paper "Vojta's conjecture and strong Bombieri–Lang", December 11, 2026 edition: abstract, Theorems B and C, remarks (lines 144–540) | [`preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex) | `4db3eaad` |
| Catalogue entry 383 (line 9405) | [`CONTENTS.md`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/CONTENTS.md#family-383) | `e8bb2694` |
| Scope of the Lean formalization (line 15, comparator table lines 33–34) | [`lean/docs/383.md`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/383.md) | `645b11f9` |

## Target

The same commit, folder `lean/`. Paths in `target_file` are relative to the repository root; in the reader columns and comments they are relative to `lean/`, and a bare line number refers to the row's own file.

| File | Blob | What it holds |
|---|---|---|
| `lean/ComparatorChallenges/TruncatedVojta.lean` | `ae32e63f` | `height_bound_on_open` (:381) and `strong_bombieri_lang` (:405), with `sorry`, and the definitions they use (E, Pair, slopeThreshold …) |
| `lean/ComparatorChallenges/TruncatedVojta.json` | `92f3af04` | solution module, theorem names, permitted axioms |
| `lean/OAI/NumberTheory/Vojta/` (569 files; `Main.lean` `1b696d52`, `Statements.lean` `66e08246`, `Geometry/HeightAndFiniteness.lean`, `Geometry/Exceptional/Properties.lean`, `Comparison/GeneralType.lean`) | tree `026b3822` | the solution module; read for the notes and the search in row LG1 |

To check the rows, clone `openai/math` next to the mihenk folder as `openai-math` and check out the commit above (see task-012); without the clone the rows are UNVERIFIED, never FAIL.

**Main path: n/a**, as in task-012.

## Method

1. **Blind pass.** A separate Claude agent was given only the three texts (the paper's lines 1–560), the comparator file with its `.json`, the whole solution folder (569 files), and fixed instructions; it did not see our reading. Its own log lists the files it opened; it declares no other file and no web use. Its summary file was saved by us from its report, because its own write of that file was refused by the tool environment. Its tool calls could not be inspected independently.
2. **Own pass.** Our rows were written without looking at the blind pass and then compared with it (below).
3. **Direction rule.** If the text asks for more than the code, the row is `mismatch`; if the code asks for less, the row is `special case` (METHOD.md, verdict table). A claim with no counterpart among the comparator statements is `not found`, only after a search of the archive; the search is described in the row.
4. **Searches.** On a sparse checkout of `lean/` at the pinned commit (211,642 Lean files): the 715 Lean files of `lean/ComparatorChallenges/`, the 569 files of the solution folder, and, for a few names, the whole of `lean/`. Keywords are given in rows LG1 and CU1.
5. **Proof status and vacuity** are recorded as notes, for information only.

## Result

| Number | Value |
|---|---|
| Check rows (statements) | 9 (9) |
| Coverage | 7/9 |
| Fidelity | 7/7 |
| Mismatches | 0 |
| Main-path share | n/a |

Other rows: 5 notes (three `reading`, one `in code, not in text`, one `citation`). All 12 located rows pass the checker.

| Row | Text | Verdict | Where in the code |
|---|---|---|---|
| BL1 | catalogue: strong Bombieri–Lang | equivalent (inside another statement) | `ComparatorChallenges/TruncatedVojta.lean:405` |
| BL2 | paper, Theorem C (i): finiteness of rational points | same | `ComparatorChallenges/TruncatedVojta.lean:413` |
| BL3 | paper, Theorem C (ii): finiteness of integral points | equivalent | `ComparatorChallenges/TruncatedVojta.lean:415` |
| BL4 | scope page: rational points | equivalent (inside another statement) | `ComparatorChallenges/TruncatedVojta.lean:413` |
| BL5 | scope page: integral sections | equivalent (inside another statement) | `ComparatorChallenges/TruncatedVojta.lean:415` |
| HB1 | paper, Theorem B: height bound off $E(X,D)$ | equivalent | `ComparatorChallenges/TruncatedVojta.lean:381` |
| HB2 | scope page: height bound | special case | `ComparatorChallenges/TruncatedVojta.lean:381` |
| CU1 | catalogue: one bound on the points of all curves of a given genus $\ge 2$ over a given field | **not found** | — |
| LG1 | scope page: Lang's geometric conjecture | **not found** among the comparator statements (proved in the solution module) | — |

## What the rows say

**Strong Bombieri–Lang and the height bound (BL1–BL5, HB1–HB2).** Theorems B and C of the paper and their summaries in the catalogue and on the scope page say what the comparator statements say. The differences are of form: the code writes integral points as sections of a scheme over the ring, takes "of finite type" as locally of finite type and quasi-compact, and defines the slope threshold and the exceptional locus as the paper does. One detail is in the code only: which primes count as contacts (HB1). The scope page's sentence on the height bound gives no form of the bound, so the code says more (HB2).

**Curves (CU1).** The catalogue entry says that for each genus $g\ge2$ and number field $K$, one bound on the number of $K$-points holds for every smooth projective curve of genus $g$ over $K$. No comparator statement gives such a bound: the closest, part (i) of strong Bombieri–Lang, gives finiteness for each curve. The scope page states this gap itself. The paper obtains the bound from its Theorem C through a published theorem of Caporaso, Harris and Mazur (note CU-n1); whether that derivation holds is not judged here. So on this point the catalogue entry states more than the comparator statements.

**Lang's geometric conjecture (LG1).** The scope page says Lean proves it; its comparator table has no row for it, and no comparator statement says it. The solution module proves it, as a lemma that is not a comparator statement (`exceptional_valid`, `Geometry/HeightAndFiniteness.lean:27`, and the structure field `PairFacts.ne_univ`, `Statements.lean:551`).

**Comparator links.** The two links in `lean/docs/383.md` for these statements (lines 33–34) point at them.

**Vacuity (note BL-n3).** Both statements exclude the set E and would hold trivially if E were all of $X$; the height bound would also hold trivially if the slope threshold were not positive. Neither is ruled out in the comparator file; both are proved in the solution module. Whether the hypothesis `Pair` (log general type) holds for some pair was not settled: it rests on the file's own definitions, and the files read give no example.

**Proof status (note BL-n4, information only).** The solution module proves the two statements (`Main.lean:69`, `:97`). The `.json` file permits only propext, Classical.choice and Quot.sound. A text search of the 1,257 OAI modules that `Main.lean` imports, with comments removed, found no `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by` or `extern`. Mathlib was not searched, and `#print axioms` was not run.

**Blind pass compared.** The blind pass made 25 scored rows (3 `same`, 7 `equivalent`, 8 `equivalent (inside another statement)`, 7 `not found`) and 22 notes; it gave the texts' versions of one claim separate rows, and it also rated as `not found` other properties proved only in the solution module (the formation of E under base change, the bounds on the slope threshold, independence of the resolution). Its verdicts agree with ours on Theorems B and C and their summaries, on Lang's geometric conjecture and on the bound for curves; we first rated CU1 `mismatch` against part (i) of strong Bombieri–Lang and adopted its `not found`, since no comparator statement is about the number of points. It rated the scope page's height-bound sentence equivalent, where we rate it `special case` (HB2). From the blind pass we took the contact detail in HB1, the slope threshold and the open question on `Pair` in note BL-n3, and the structure `Setup` in LG1.

No row finds a text that states something different from a comparator statement; two catalogue and scope-page claims have no comparator statement.

## Context

The catalogue summarizes the manuscripts' results (CONTENTS.md:7-9; README.md:7, 21); its Lean link marks that a formalization exists, not which sentences it covers. CU1 records only that no comparator statement gives this bound; the entry attributes it to the papers.

task-012 checked family 384 of the same release in the same way. task-008 compared five of the statement files L. Alpöge released on 7 December 2026, among them strong Bombieri–Lang; the paper of this task mentions that announcement (note BL-n5). Comparing the two Lean formalizations is not part of this task.

## Re-check

Re-checked on 2026-12-16 against openai/math d8a83e95 (14 December 2026). ComparatorChallenges/TruncatedVojta.lean gained one line (line 251: a local instance attribute placed before the definition IsOrder); every other line is unchanged, so the ten located rows of this task sit one line lower in the new version (BL1 406, BL2 414, BL3 416, BL4 414, BL5 416, HB1 382, HB2 382, CU-n1 406, BL-n2 330, BL-n5 406) with the same text. The instances it prefers (IsLocalRing, Nontrivial) are Prop-valued classes, so by our reading it cannot change what a statement says. TruncatedVojta.json, the solution files cited in the rows, lean/docs/383.md lines 11, 15 and 33-34 (text) and the CONTENTS.md entry are unchanged; only the line anchors of the comparator links in lean/docs/383.md moved (the three to TruncatedVojta.lean by one). The rows stay pinned to 0a7d702b; no verdict is affected.

## Not evaluated

- Whether the proofs are correct, in Lean or in the papers; whether the derivation of the bound for curves from Theorem C holds.
- Whether `Pair` holds for some pair (note BL-n3); the definitions Big, Canonical and Resolution were unfolded only one level.
- The rest of family 383: the abc statements, Vojta's truncated height inequality, effective and relative Vojta, Zilber–Pink (planned as separate parts).
- The paper beyond lines 144–560, and the other two papers of the family.
- A comparison of OpenAI's Lean statements with L. Alpöge's (task-008) or with other formalizations.
