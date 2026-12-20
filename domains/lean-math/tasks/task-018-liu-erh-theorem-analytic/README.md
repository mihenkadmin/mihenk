# task-018: B. Liu's written account of the ERH proof: Theorem 1.2 and the analytic argument, against the Lean development

**Type:** statement fidelity (a written account against the Lean development it describes). **Checked:** 2026-12-20. Dates in this task, including `checked_on` in the table, are UTC days. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım; a first blind pass and a third reading of five rows were made by separate Claude agents. **Layout:** format mihenk-v0, with the reader columns. **Status: provisional.**

> **This task does not judge any proof.** It asks only whether each selected statement of the account says the same thing as the Lean statement that plays its part. Whether the account's arguments or the Lean proof are correct is not examined here, and nothing in the table says they are or are not.
>
> **Provisional, not reviewed by a person.** The rows were reviewed only by other chats of the same auditor. A mathematician's review is needed before they are cited, above all for the four `mismatch` rows and for rows B3 and B5.
>
> **Same model family.** The blind pass, the third reading and the final rows were all made by Claude. Agreement between them may reflect shared habits rather than independent confirmation.
>
> **Conflict of interest.** The AI used to prepare this comparison is made by the company whose model was used to obtain the Lean proof compared here. The written account states that AI models, including models from that company, assisted in its preparation (Acknowledgments, `Alpoge_ERH_v1.tex` line 1737, PDF page 37). Every row gives the file and line it rests on, so that it can be checked without trusting the auditor.

## Scope

B. Liu's account (Hexagon `2612.04369v1`, 1232 pages) states, in its abstract (`Alpoge_ERH_v1.tex` line 69, PDF page 1) and again at the start of §1 (line 84, PDF page 16), that it aims to reconstruct in full the proof in Lean, by Alpöge, Anonymous and Claude, of the extended Riemann hypothesis (ERH) for Dedekind zeta functions. Its abstract describes the proof in two links: with weights attached to Frobenius classes and a Mellin transform, ERH is brought down to an upper bound for a finite weighted sum over primes; then an inequality for tensors in four variables relates prime-by-prime contributions to a global height. The rows were selected before the comparison, by written rules:

- **(a) The main theorem**: Theorem 1.2, its conclusion (A1), its hypothesis (A2) and its last sentence (A3).
- **(b) The first link of the chain**, as the account states it: the Frobenius weights and the split primes (B1), the kernel (B2), Input 1.1 (B3), and the lemmas and propositions of Part X with the two steps of the proof of Theorem 1.2 (B4–B12): Lemma 115.A, Lemma 115.1, Proposition 115.2, Lemma 116.A, Lemma 116.1, Proposition 117.A, Lemma 117.1, and the steps "Continuation of the logarithmic derivative" and "Exclusion of zeros".

The second link (the tensor and height statements: Inputs 32.1, 6.1 and 8.1, Theorem 91.2, Corollary 114.40 and Propositions 114.1, 114.3, 114.18, 114.35, 114.36, 6.2 and 8.2) is mapped in task-019 under the same rules.

## Why this task

The account is a long written proof that presents itself as a reconstruction of a Lean proof. A reader of it needs to know, statement by statement, whether the Lean development states what the account says, and where the two take different routes. Its main theorem is stated under an assumption (Input 1.1); this task also records what the Lean development does with that assumption.

## Source

B. Liu, *On a complete written proof of the Extended Riemann Hypothesis for Dedekind zeta functions*, Hexagon, `hexagon:2612.04369v1`, version 1 of 19 December 2026, <https://hexagonmath.org/2612.04369v1>, licence CC BY 4.0 (as shown on that page). Read on 2026-12-20. We paraphrase it in our own words and quote at most a few words.

| File | SHA-256 | Notes |
|---|---|---|
| source `hexagon-2612.04369v1-source.zip` (<https://hexagonmath.org/src/2612.04369v1>), holding `Alpoge_ERH_v1/Alpoge_ERH_v1.tex` | `2230d40b77dc83b8e844b4e78be498c10a24f8d9722d37021da2894bb33fcfa0` (3,985,734 bytes) | locations in `source_location` are lines of this file |
| PDF `2612.04369v1.pdf` (<https://hexagonmath.org/pdf/2612.04369v1>) | `15fc9caa9f5312f35712bf700f08c4c26991d3d97a1e3af8d152bf3037b32045` (6,906,586 bytes, 1232 pages) | page numbers in `source_location` are pages of this file, checked in it |

The rows use: §1 (lines 81–140, PDF pages 16–17: the definitions of $a_c(p)$, $\mathcal Q_L$ and the kernel, Input 1.1, Theorem 1.2) and Part X (lines 98898–99419, PDF pages 1222–1229: Sections 115–117 and the proof of Theorem 1.2). Theorem and equation numbers are those of the PDF.

## Target

`AndrewVSutherland/alpoge-anon-claude`, commit `d4095ece07abc1a29b3b774a14932f72dc158b13` (20 December 2026, 04:39 UTC), Apache License 2.0: project `projects/14-l-function-zeros` (Lean v4.34.1, Mathlib `d13f23b7`) and the published statement file `statements/ExtendedRiemannHypothesis.lean`. The same target as task-017.

The account cites the release of 12 December 2026, whose identifiers are machine codes. The rows point at the readable edition. **Coded originals.** For every target file except the published statement file, the row's comment names the coded file of the release (`original/Arithmetic_part12of14.tar.gz`, folder `Arithmetic/project-zeros/src/`; the archive's SHA-256 matches `original/tarballs.sha256`) and the coded name at the same line. For each of these files we checked that the readable file equals the coded file line for line once every identifier is replaced by a placeholder; so each statement is the same as in the release apart from names. The name tables in `names/` were used to find things; the Lean text is the authority.

The checker routes the rows to a clone of `alpoge-anon-claude` named `alpoge-anon-claude` next to the mihenk folder, as for task-017.

## Method

- **Two readings and a third.** A blind pass by a separate Claude agent, on a folder holding only excerpts of the account (the lines above, without Part XI, see "Not evaluated") and the Lean project with the name tables, and with fixed instructions; our own pass, written to a file before the blind pass was read. **The two readings diverged on 5 of the 15 scored rows** (A2, B4, B6, B9, B10), counted before reconciliation. A third reading by another separate agent, given only those five statements and neither earlier reading, decided them, with a check by us.
- **Directed search.** After reconciliation, for each `mismatch` or `not found` row (B4, B6, B8, B9) we searched once more for a Lean statement, a combination of statements or a proof step that gives the account's claim. The names and files searched are in each row.
- **`equivalent (inside another statement)`.** In this task the label covers two cases: the claim is one part of a larger Lean statement, or it is a step inside a Lean proof (as in tasks 001–003). Each such row says which case it is. The same rule applies to every row: where the Lean counterpart is a proof step, the row compares the account's statement with that step and gives a verdict.
- **Statements under an assumption.** For a statement that the account makes under Input 1.1, we first looked for a Lean statement of the same "assumption implies conclusion" form; where there is none and Lean proves the conclusion without the assumption, the row is `special case` and says so.
- **Numbers and definitions.** Where a definition holds a number or a threshold, it was opened one level and the numbers compared. Comparisons that need arithmetic or a combination of statements are written in the row as "our inference", step by step.
- **`not found`** would mean: not found in `d4095ec` after the search written in the row. No row ended with it.
- Labels are those of [METHOD.md](../../../../METHOD.md) §3. `basis (not scored)` rows let the checker confirm the theorems a row's reasoning rests on (B3-b1 to B3-b3). Note B4-n1 is `note: reading`.

## Result

| Number | Value |
|---|---|
| Check rows (statements) | 15 (15) |
| `same` | 3 (A1, B1, B2) |
| `equivalent` | 1 (B7) |
| `equivalent (inside another statement)` | 4 (B3, B5, B11, B12) |
| `special case` | 3 (A2, A3, B10) |
| `mismatch` | **4** (B4, B6, B8, B9) |
| `not found` | 0 |
| Coverage | 15/15 = 100% |
| Fidelity | 11/15 = 73% |
| Main-path share | n/a |

Other rows: 3 `basis (not scored)`, 1 note. All 19 rows are located and pass the checker with a clone of `alpoge-anon-claude` at `d4095ec`.

| Row | Account | Lean | Verdict |
|---|---|---|---|
| A1 | Theorem 1.2, conclusion | `ExtendedRiemannHypothesis.Statement` | same |
| A2 | Theorem 1.2, under Input 1.1 | `theoremProved` (no hypothesis) | special case |
| A3 | Theorem 1.2, last sentence | `theoremProved` | special case |
| B1 | $a_c(p)$, $\mathcal Q_L$ | `frobeniusWeight`, `identityFrobeniusPrimes` | same |
| B2 | kernel $W$, $K_X$ | `regularizedInv`, `regularizedLog` | same |
| B3 | Input 1.1 | `logBound_160` + `oneLePrimes`, combined in a proof | equivalent (inside another statement) |
| B4 | Lemma 115.A, the multiplier $M$ | closed form only for $\Re s>0$, as factors combined in a proof; $M(0)=4$ as a mass; $M'(0)$, $b\ge0$ and the part $\Re z\le0$ not found | mismatch |
| B5 | Lemma 115.1 | `ioiEqPrimes_2` and a proof step | equivalent (inside another statement) |
| B6 | Proposition 115.2 | `WeightedPrimeSumBound.cardLeRexp`: $q$ from $x^A$, not $x^{A-1/4}$, relative to the $A$ of Input 1.1 (confidence medium) | mismatch |
| B7 | Lemma 116.A | `cardIdealEqFinrank_2`, `differentiableOnEqExp_2` | equivalent |
| B8 | Lemma 116.1 | `finrankFinrankPos_21`: some $B$, not every $B>A$; no unconditional limit formula | mismatch |
| B9 | Proposition 117.A | proof steps of `integrableOnStrictBound_2`, per class, with $\lvert R_{\mathbb Q}\rvert$ | mismatch |
| B10 | Lemma 117.1 | `integrableOnStrictBound_3`, under a weaker assumption | special case |
| B11 | proof of Theorem 1.2, first step | proof step `hcont` | equivalent (inside another statement) |
| B12 | proof of Theorem 1.2, second step | proof steps `hNeInProof`, `hrefl` | equivalent (inside another statement) |

**Verdicts changed after the two readings.**

- **B3**, raised by the third reading: `mismatch` → `equivalent (inside another statement)`. Our own pass and the blind pass both compared Input 1.1 with `TruncatedWeightedPrimeSumBound`, a weaker statement that the analytic part of the Lean proof uses, and found the account's form stronger. The third reading found the Lean statements that have Input 1.1's form, with the same window for $v$, one $v$ for all classes, the same cutoff and the same error term.
- **B4**, by the directed search: `not found` (the third reading's verdict) → `mismatch`, because $M(0)=4$ was found in a proof step and in a statement.
- **B9**, by the rule for proof steps: `not found` → `mismatch`, comparing the account's proposition with the Lean proof steps that play its part.

The directed search did not change B6 or B8.

## What the rows say

**The main theorem and the input.** For each field, the conclusion of Theorem 1.2 says what the published statement of ERH says (A1). The account states the theorem under Input 1.1; the Lean development proves the conclusion without any assumption (A2, A3). It also proves Input 1.1 itself, not as one statement: two theorems, `logBound_160` and `oneLePrimes`, are combined in a proof, and together they give the account's input with the same quantifiers, window, cutoff, main term and form of error (B3).

**The analytic argument takes a different route in Lean.** The definitions agree (B1, B2), and the Lean smoothing reproduces the account's prime weight and its Mellin multiplier (B4, B5; our inference, checked numerically). But the Lean development works one Frobenius class at a time rather than with a field and its subgroup, reaches the field only by linearity at the end (B9, B11), never divides by the multiplier (note B4-n1), and obtains zero-freeness on $\Re s>\tfrac12$ by an exponential rather than by counting residues (B12). Where Lean has a statement of the same kind, it is often weaker in one respect and stronger in another; the rows say which.

**Four statements say more than their Lean counterparts.** For Lemma 115.A, the code has the closed form of $M$ only for $\Re s>0$; the account states it, with holomorphy and no zeros, on the whole strip $|\Re z|<1$, and states $M'(0)=-2/3$ and $b\ge0$ (B4). Proposition 115.2 lets $q$ start lower, at $x^{A-1/4}$, for the $A$ of Input 1.1, where the code starts at $x^A$. The difference lies in how $A$ is tied to Input 1.1: with $A+1$ in place of $A$, the account's range lies inside the code's (B6, our inference). Lemma 116.1 states a split prime for every $B>A$ and an unconditional limit formula, where Lean has some $B$ and no such formula (B8). Proposition 117.A gives a signed upper bound by $nR_{\mathbb Q}$, where the Lean steps give a bound in terms of $\lvert R_{\mathbb Q}\rvert$ (B9). These are statements about what the Lean development states, not about whether the account's arguments hold.

## Not evaluated

- Whether the account's arguments or the Lean proof are correct.
- Sections 1.3–1.8 compare the account with other written work, not with the Lean development; they are not mapped.
- The source file also contains a part titled 'Comparison with the formal proof' (Alpoge_ERH_v1.tex, lines 99420–100321) inside an \iffalse block; it does not appear in the PDF, and no row uses it.
- The account describes its derivation of Input 1.1 as a conditional deduction (§1, 'Proof of Input 1.1'). This map says nothing about whether the account or the Lean proof is correct.
- The second link of the chain (task-019) and the account's other parts.
