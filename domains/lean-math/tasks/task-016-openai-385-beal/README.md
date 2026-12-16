# task-016: OpenAI's family 385: Beal's conjecture, Fermat's Last Theorem and three further results the catalogue lists

**Type:** statement fidelity (texts that describe a Lean formalization, against its comparator statements). **Checked:** 2026-12-16. Dates in this task, including `checked_on` in the table, are UTC days. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım; a first blind pass was made by a separate Claude agent. **Layout:** format mihenk-v0, with the reader columns. **Status: provisional.**

> **This task does not judge any proof.** It asks only whether each text says the same thing as the Lean statement it describes. The catalogue says Lean "proves Beal's conjecture"; whether that proof, or any proof in the family, is correct is not examined here, and nothing in the table says it is or is not.
>
> **Provisional, not reviewed by a person.** The verdicts were reviewed only by other chats of the same auditor. A mathematician's review is needed before they are cited, above all for the four `not found` rows.
>
> **Same model family.** The blind pass and the final rows were both made by Claude. Agreement between them may reflect shared habits rather than independent confirmation.
>
> **Conflict of interest.** The audited work is OpenAI's. The auditor, Claude, is a model of Anthropic, a competitor of OpenAI. Every verdict is given with the file and line it rests on, so that it can be checked without trusting the auditor.

**Scope.** This task asks only whether each text says the same thing as the Lean statement it describes. It says nothing about whether the proofs, in Lean or in the papers, are correct.

## Why this task

Family 385 of OpenAI's update of 14 December 2026 in `openai/math` ("Beal's conjecture and powerful progressions") has four papers and a comparator table with two rows: Beal's conjecture and Fermat's Last Theorem. Its scope page, `lean/docs/385.md`, says Lean proves Beal's conjecture and, in the equal-exponent case, Fermat's Last Theorem, and that the main theorems of the other three papers are outside the formalization. The catalogue entry (`CONTENTS.md:9455`) lists more: the Nagell–Ljunggren equation over the positive integers, the rational Catalan equation with a sign on each term, and a theorem on powerful progressions that it says yields the Erdős–Mollin–Walsh conjecture. This task asks, for each result that the paper's main theorem, the scope page or the catalogue entry states, whether a comparator statement says the same.

## Source

Repository `openai/math`, commit `d8a83e95f2784780115951f4e26343f0de305676` (14 December 2026), read on 2026-12-16, under the Apache License 2.0 (its `LICENSE`). We paraphrase the texts in our own words and quote at most a few words.

| Text | File | Blob |
|---|---|---|
| Scope of the Lean formalization for family 385 (Scope paragraph, line 12; the sentence on line 14; comparator table lines 18–23) | [`lean/docs/385.md`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md) | `8f7262b8` |
| Catalogue entry of family 385 (line 9455; the four paper entries follow) | [`CONTENTS.md`](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/CONTENTS.md) | `19c168ea` |
| Paper 1, *Beal's conjecture and primes of order three*: Theorem 1.1 (lines 115–120), the equal-exponent sentence (127), the Nagell–Ljunggren corollary (3424–3431), the signed Catalan theorem (3462–3470), the Fermat reduction (706–716) | `preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex` | `45b9668f` |
| Paper 2, read for comparison only: the theorem on powerful progressions (lines 238–242) | `preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/build/main.tex` | `0c61c5d1` |

## Target

The same commit, folder `lean/`. Paths in `target_file` are relative to the repository root; in the reader columns and comments they are relative to `lean/`.

| File | Blob | What it holds |
|---|---|---|
| `lean/ComparatorChallenges/Beal.lean`, `Beal.json` | `11bb73aa`, `71bdfa05` | the comparator statement `BealConjecture.beal_conjecture` (:22-27; the proof is a `sorry` placeholder) |
| `lean/ComparatorChallenges/FermatLastTheorem.lean`, `FermatLastTheorem.json` | `1e59cb76`, `f50dd9b8` | the comparator statement `OAI.NumberTheory.Beal.fermatLastTheorem` (:22-23) |
| `lean/OAI/NumberTheory/Beal/Main.lean`, `GCD.lean`, `FermatLastTheorem.lean` | `31b30a96`, `9a18f2d1`, `4226e588` | the solution chain: the prime form, the gcd form, Fermat's Last Theorem |
| `Mathlib/NumberTheory/FLT/Basic.lean` at Mathlib `d13f23b7` | `d63cf09e` | Mathlib's definition of `FermatLastTheorem` (:52-64), opened one level |

Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612` is the version pinned in the `lake-manifest` of `openai/math` at `d8a83e95` (and at `0a7d702b`). It is not the Mathlib of tasks 005–006.

**Two clones of `openai/math`.** Tasks 012–015 stay pinned to `0a7d702b` (clone folder `openai-math`); this task is pinned to `d8a83e95` and reads a separate clone, `openai-math-d8a83e95`, because the update changed `ComparatorChallenges/TruncatedVojta.lean` and the line numbers of task-013 with it. The checkers route a row by its `target_work` and `target_version`. With both clones and the Mathlib clone present, all located rows pass; without the Mathlib clone `MATH-n1` is UNVERIFIED, and without the second clone every row of this task is. The root README says how to clone each folder.

**Main path: n/a**, as in task-012.

## Method

As in tasks 013–015: a blind pass by a separate Claude agent on a narrow folder (the scope page, the catalogue entry of the family, excerpts of the two papers, the two comparator files with their `.json`, an index of the theorem names in all 457 comparator `.json` files, the 655 files of `lean/OAI/NumberTheory/Beal/` and Mathlib's `FLT/Basic.lean`) and fixed instructions; then our own pass, written to a file without looking at the blind pass, and a comparison. Our own searches were made on a sparse checkout of `lean/` at the pinned commit (212,303 Lean files, counted on disk): all 1,177 files of `lean/ComparatorChallenges/` (the 457 top-level `.lean` files with their `.json` files, and the 262 files of the subfolder `HodgeConjectureCMAbelianVarieties`), the 655 files of `Beal/`, and for a few names the whole tree. The keywords are in rows EQ1, NL1, CA1 and EM1. The blind pass saw only the comparator index for the comparator files other than the two Beal and Fermat ones; our own search read all of them.

Each result that a text states gets one scored row against the comparator statements. Where no comparator statement has it, the row is `not found` after a search written into the row. Results that only the papers state, and not the catalogue, get no row (note PAP-n1). Basis types follow the table: `reading`, `definitional unfolding` (one Mathlib level, for Fermat's Last Theorem) and `one reasoning step` (gcd above 1 iff some prime divides the bases). No new table column was added.

## Result

| Number | Value |
|---|---|
| Check rows against the comparator statements (statements) | 9 (9) |
| Same or equivalent | **5** (BL1–BL3: Beal's conjecture; FL1–FL2: Fermat's Last Theorem) |
| Not found among the comparator statements | **4** (EQ1, NL1, CA1, EM1) |
| Coverage | 5/9 = 56% |
| Fidelity | 5/5 = 100% |
| Mismatches | 0 |
| Main-path share | n/a |

Coverage and fidelity count only comparator statements. Other rows: 6 notes (all `reading`). All 9 located rows pass the checker when both `openai/math` clones and the Mathlib clone are present.

| Row | Text | Against the comparator statements |
|---|---|---|
| BL1 | paper Theorem 1.1 (115–120) | **equivalent** to `beal_conjecture` (`Beal.lean:22-27`); the paper says a prime divides all three bases, the code says the gcd is above 1 (one step) |
| BL2 | scope page, line 12, first sentence | **equivalent**, as BL1 |
| BL3 | catalogue, line 9455, the equation sentences | **equivalent**, same statement |
| FL1 | scope page, line 12, second sentence | **equivalent** to `fermatLastTheorem` (`FermatLastTheorem.lean:22`), after opening Mathlib's definition (MATH-n1) |
| FL2 | catalogue: the equal-exponent case and Fermat's Last Theorem | **equivalent**, same statement |
| EQ1 | paper line 127: with equal exponents the conjecture and Fermat's Last Theorem are the same statement | **not found**: the comparator statements state the two separately; the solution folder proves Fermat's Last Theorem by applying `beal_conjecture` with equal exponents (SOL-n1), but the implication is not stated there as a theorem |
| NL1 | catalogue: the Nagell–Ljunggren equation over the positive integers | **not found** (no Lean file names it) |
| CA1 | catalogue: the rational Catalan equation with signs | **not found** (the comparator `Catalan.lean` concerns Catalan's constant) |
| EM1 | catalogue: the powerful-progression theorem behind the Erdős–Mollin–Walsh conjecture | **not found** (a definition of powerful numbers exists; no statement on three-term progressions) |

## What the rows say

**Beal's conjecture and Fermat's Last Theorem: the texts and the comparator statements agree.** The paper, the scope page and the catalogue all state Beal's conjecture for positive integers with exponents at least 3; the comparator states it over nonzero naturals with exponents above 2 and concludes that the gcd of the bases is above 1, which is the prime-divisor form by one step. Fermat's Last Theorem is stated with Mathlib's definition: naturals, all three numbers nonzero, exponent at least 3. We found no difference between the texts and these two statements.

**Three results that the catalogue lists have no comparator statement and no Lean statement that we found.** The catalogue entry names the positive Nagell–Ljunggren equation, the signed rational Catalan equation and the Erdős–Mollin–Walsh conjecture. The scope page lists none of them, and places the main theorems of the other three papers outside the formalization. These three rows say only that the Lean files contain no statement of them; this is a statement about what is formalized, not about what the papers prove. The Nagell–Ljunggren and Catalan results are stated in paper 1 (rows NL1, CA1), the powerful-progression result in paper 2 (row EM1).

**The equivalence sentence (EQ1).** The paper's remark that the two statements coincide when the exponents are equal is background for its introduction. The solution folder proves Fermat's Last Theorem by applying `beal_conjecture` with equal exponents after Mathlib's reduction to coprime bases (note SOL-n1), but the implication is not stated there as a theorem (the file's comment points to `flt_of_beal_conjecture` in Formal Conjectures). We did not find the converse as a theorem either; by our reading it is a short step, which we have not looked for further.

**Notes.** SOL-n1 describes the solution chain (prime form, gcd form, Fermat's Last Theorem through Mathlib's coprime reduction); MATH-n1 opens the Mathlib definition; SRY-n1 records the `sorry` placeholders of the comparator files; PS-n1 is the proof-status note below; PAP-n1 is the one note for results that only the papers state; HT-n1 records the catalogue's last sentence, on the papers' method, which is not compared.

**Blind pass compared.** The blind pass gave the same verdict for each of the nine texts, with one difference of wording on the equivalence sentence (it reads "not found among the comparator statements" and says the converse is not written in Lean). It found no theorem stated under an unproved hypothesis on the path of `Main.lean`, by theorem name rather than by a full dependency trace; we did not make a separate check of that. The blind pass could see the other comparator files only by their theorem names in the index; our own search read all of them.

**Proof status (information only).** A text search of the 925 OAI modules imported, directly or indirectly, by the two solution modules (655 of them under `Beal/`), with comments removed, found no `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by` or `extern`. Mathlib was not searched, and `#print axioms` was not run. This does not say the proofs are correct. See also the outside report below.

**Outside checks.** An outside report (A. Sutherland, MIT, <https://math.mit.edu/~drew/beal/>, last updated 2026-12-15 15:21 UTC, for openai/math `d8a83e95`) states that the solution modules build with no errors, that the Lean kernel and lean4lean re-check all 925 modules (924 for Beal's solution, 925 for Fermat's), that `#print axioms` gives only `propext`, `Classical.choice` and `Quot.sound` for both theorems, and that the comparator runs accept both solutions. The report itself says that whether the statements match what the papers claim is a separate question that these checks do not settle; this task checks that part. We did not reproduce the report's checks.

**Formal Conjectures.** By our comparison, the definition `bealConjecture` and the statement of `beal_conjecture` in the comparator file are identical to those in Formal Conjectures (`FormalConjectures/Wikipedia/BealConjecture.lean`, the same file at commits `dafc97c41c5b3807281840878d096534769e7876`, `9ffa7bd5a460631db90ce965bf3121f3d66d31fb` and `e7cc25ef7907e85531f9d50f775cf9f341359c46`); the outside report states the same for `dafc97c4`, comparing source text. The differences we found are outside the statement: the comparator file imports Mathlib instead of the Formal Conjectures utilities, has no docstring or category attribute, and leaves out the two further theorems of that file (a solved special case for the exponents 11, 11, 5, and `flt_of_beal_conjecture`).

## Not evaluated

- Whether the proofs are correct, in Lean or in the papers.
- The results that only the papers state and the catalogue does not list (for example the theorems on primes of order three); the scope page says they are not covered.
- The other three papers' main results and the four papers' proofs.
- A comparison of OpenAI's Lean statements with other formalizations.
