# task-012: OpenAI's ERH release (openai/math, family 384), texts against Lean statements

**Type:** statement fidelity (texts that describe a Lean formalization, against its comparator statements). **Checked:** 2026-12-12. Dates in this task, including `checked_on` in the table, are UTC days. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım; a first blind pass was made by a separate Claude agent. **Layout:** format mihenk-v0, with the reader columns. **Status: provisional.**

> **Provisional, not reviewed by a person.** The verdicts were reviewed only by other chats of the same auditor. A mathematician's review is needed before they are cited, above all for the rows that rest on a standard argument the code does not state (ER2, ER4) and for the `special case` rows.
>
> **Same model family.** The blind pass and the final rows were both made by Claude. Agreement between them may reflect shared habits rather than independent confirmation.
>
> **Conflict of interest.** The audited work is OpenAI's. The auditor, Claude, is a model of Anthropic, a competitor of OpenAI. Every verdict is given with the file and line it rests on, so that it can be checked without trusting the auditor.

**Scope.** This task asks only whether each text says the same thing as the Lean statement it describes. It says nothing about whether the proofs, in Lean or in the paper, are correct.

## Why this task

On 12 December 2026 OpenAI published, in its repository `openai/math`, a paper claiming a proof of the extended Riemann hypothesis for Dedekind zeta functions (result family 384), with a Lean formalization and five "comparator" statements that the formalization is said to prove. Four texts describe what was proved: the paper, the repository's catalogue entry, the preprint's README and a page on the scope of the Lean formalization. This task compares those descriptions with the comparator statements, as tasks 005 and 008 did for other statements of the same kind.

## Source

Repository `openai/math`, commit `0a7d702ba75db81ba09de7600adeefcd637588c1` (12 December 2026, "Add December 12 mathematics manuscripts and Lean formalizations"), read on 2026-12-12. The repository is under the Apache License 2.0 (its `LICENSE`, blob `261eeb9e`, the same as `lean/LICENSE`). We still paraphrase the texts in our own words and quote at most a few words; the `needle` of each row is a short expression on the target line.

| Text | File | Blob |
|---|---|---|
| Paper, December 11, 2026 edition: abstract, main theorem, corollary, remarks (lines 72–141) | [`preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex) (and `paper.pdf`, blob `6d405a2f`) | `d2783a3c` |
| Catalogue entry 384 (line 9439) | [`CONTENTS.md`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/CONTENTS.md#family-384) | `e8bb2694` |
| Scope of the Lean formalization | [`lean/docs/384.md`](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/384.md) | `24f6658b` |
| Preprint README (read; it repeats the abstract) | `preprints/…-December-11-2026/README.md` | `10a0a62f` |

## Target

The same commit, folder `lean/`. Paths in `target_file` are relative to the repository root; in the reader columns and comments they are relative to `lean/`, and a bare line number refers to the row's own file.

| File | Blob | What it holds |
|---|---|---|
| `lean/ComparatorChallenges/ExtendedRiemannHypothesis.lean` | `0b5f25ae` | RH (:58), GRH for primitive Dirichlet characters (:81), ERH (:110), with `sorry` |
| `lean/ComparatorChallenges/HeckeArtin.lean` | `9441bcdf` | Hecke (:66) and Artin (:102) statements, with `sorry` |
| `lean/ComparatorChallenges/ExtendedRiemannHypothesis.json`, `HeckeArtin.json` | `82f4a13d`, `0df263f1` | solution modules, theorem names, permitted axioms |
| `lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Main.lean` | `647e16bc` | the solution module for Hecke and Artin; read for the notes only |
| `lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean` | `f6bed7af` | the solution module for RH, GRH and ERH; read for the notes only |

The comparator file `ExtendedRiemannHypothesis.lean` and `FormalConjectures.lean` carry the header "Copyright 2026 The Formal Conjectures Authors", Apache License 2.0, "This file was modified".

These files are not in this repository. To check the rows, clone `openai/math` next to the mihenk folder as `openai-math` and check out the commit above; the checker then finds them (`--root openai=<dir>`, or `-OpenAI <dir>` in PowerShell). Without the clone the 13 rows are UNVERIFIED, never FAIL.

**Main path: n/a.** The main-path share counts rows that have a companion row in Shore's dataset of the original archive. This task's target is another formalization, with no such dataset, so the share is not defined.

## Method

1. **Blind pass.** A separate Claude agent was given only the four texts (the paper's lines 1–145), the two comparator files with their `.json` files, the two solution files, and fixed instructions; it did not see our reading. Its own log lists the files it opened; it declares no other file and no web use. It wrote its generator script outside its folder, as it reports; the script writes only its table. Its tool calls could not be inspected independently.
2. **Own pass.** Our rows were written without looking at the blind pass and then compared with it (below).
3. **Direction rule.** If the text asks for more than the code, the row is `mismatch`; if the code asks for less, the row is `special case` (METHOD.md, verdict table).
4. **Definitions.** Each definition the comparison depends on is unfolded one level and named in `reader_unfolds`. Mathlib's definitions (RiemannHypothesis, DirichletCharacter.LFunction, NumberField.dedekindZeta) were read from the comparator files' docstrings and general knowledge, not from a Mathlib checkout; the rows say where.
5. **Proof status and vacuity** are recorded as notes, for information only; they do not change a verdict. We do not infer that a statement is proved from its being named as proved.

## Result

| Number | Value |
|---|---|
| Check rows (statements) | 8 (8) |
| Coverage | 8/8 |
| Fidelity | 8/8 |
| Mismatches | 0 |
| Main-path share | n/a |

Other rows: 5 notes (three `reading`, one `in code, not in text`, one `citation`). All 13 located rows pass the checker.

| Row | Text | Verdict | Where in the code |
|---|---|---|---|
| ER1 | paper, main theorem: ERH for every number field | equivalent | `ComparatorChallenges/ExtendedRiemannHypothesis.lean:110` |
| ER2 | paper: the case $K=\mathbb Q$ is RH | equivalent | `ComparatorChallenges/ExtendedRiemannHypothesis.lean:58` |
| ER3 | scope page: GRH for primitive Dirichlet characters | same | `ComparatorChallenges/ExtendedRiemannHypothesis.lean:81` |
| ER4 | catalogue entry: "Dirichlet $L$-functions" | equivalent | `ComparatorChallenges/ExtendedRiemannHypothesis.lean:81` |
| ER5 | scope page: finite-order Hecke $L$-functions | same | `ComparatorChallenges/HeckeArtin.lean:66` |
| ER6 | paper, corollary: Hecke part | special case | `ComparatorChallenges/HeckeArtin.lean:66` |
| ER7 | scope page: Artin $L$-functions | same | `ComparatorChallenges/HeckeArtin.lean:102` |
| ER8 | paper, corollary: Artin part | special case | `ComparatorChallenges/HeckeArtin.lean:102` |

## What the rows say

**ERH and RH (ER1, ER2).** The paper's main theorem says what the comparator statement says. The comparator quantifies over every continuation of $\zeta_K$ that is holomorphic away from $s=1$, because Mathlib's `dedekindZeta` is only the Dirichlet series; such a continuation exists and is unique, so this is the same claim (ER1; on existence, note ER-n1). The RH statement is Mathlib's form, for all non-trivial zeros; the paper derives the strip form for $K=\mathbb Q$; the two agree by the classical location of the zeros (ER2).

**Dirichlet characters (ER3, ER4).** The scope page says "primitive", as the comparator statement does (ER3). The catalogue entry says the result holds for Dirichlet $L$-functions without the word, but only for zeros in the open strip. There the zeros of an imprimitive $L$-function are those of the primitive one, since the finitely many Euler factors in which they differ vanish only on $\Re s=0$; so the entry's claim is equivalent to the primitive statement (ER4). As in ER2, the code does not state this standard step.

**Hecke and Artin (ER5–ER8).** The scope page describes the two statements exactly, including that any finite set of Euler factors may be omitted and, for Hecke $L$-functions, holomorphy in the whole strip (ER5, ER7). The paper's corollary states only the location of zeros (and, for Artin, of poles), so the code says more there (ER6, ER8). The code sets the Euler factor to 1 at ramified primes, which the texts do not say (note ER-n4). As the paper says, nothing excludes poles of Artin $L$-functions on the line (note ER-n3).

**Comparator links.** All five links in `lean/docs/384.md` (lines 17–21) point at the statement they name.

**Proof status (note ER-n2, information only).** The solution modules named in the `.json` files prove the five statements from one theorem, `dedekindZeta_criticalLine` (`Main.lean:16`). The `.json` files permit only the axioms propext, Quot.sound and Classical.choice. A text search of the 631 Lean files under `OAI/NumberTheory/ExtendedRiemannHypothesis/`, with comments removed, found no `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by` or `extern`. The 86 imported modules outside that folder were not searched, and `#print axioms` was not run.

**Blind pass compared.** The blind pass made 15 scored rows (7 `same`, 3 `equivalent`, 3 `special case`, 1 `mismatch`, 1 `not found`) and 23 notes; it scored the texts' versions of one claim separately where we give one row and name the other texts in the comment. Its verdicts agree with ours on ERH, RH, GRH for primitive characters, and the Hecke and Artin statements, and it also found the five links correct and none of the statements vacuous. It rated the catalogue's "Dirichlet $L$-functions" a `mismatch`, reading the entry as asking for more than the primitive statement; our own pass had rated it `special case` against the Hecke statement. After review we rate it `equivalent` (ER4): the entry speaks only of the open strip, where imprimitive and primitive characters have the same zeros. It rated as `not found` the paper's remark that the hypothesis for one field already locates the zeros and poles of the Artin $L$-functions of that extension (main.tex:119-121); we read this as a statement about the paper's argument, not about the Lean formalization, and record it unscored in note ER-n3. It named one solution-side lemma (`regularOffLine`, `FormalConjectures.lean:124`) that covers imprimitive characters in the strip; we cite it in ER4, though the verdict does not rest on it.

No row finds a text that claims more than the Lean statements say.

## Context

task-005 compared the standard statements of RH and GRH with the Lean statements of the original archive and the compact edition. task-008 compared five of the statement files L. Alpöge released on 7 December 2026, one of them the extended Riemann hypothesis, with standard sources. The paper of this task mentions Alpöge's announcements and his Lean file of claimed statements (note ER-n5).

## Not evaluated

- Whether the proofs are correct, in Lean or in the paper; we did not build the project or run `#print axioms`.
- The 86 imported modules outside the solution folder.
- A comparison of OpenAI's Lean statements with L. Alpöge's (task-008) or with other formalizations: Lean against Lean is not part of this task.
- The paper beyond lines 72–141, and its later sections and appendices.
- Other result families of the same release, and later commits.
