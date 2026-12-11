# task-005: the statements of RH and GRH

**Type:** statement fidelity, the first task of this type. **Checked:** 2026-12-03. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım. **Layout:** format mihenk-v0, with the reader columns (see [schema/README.md](../../../../schema/README.md#reader-mode)).

## Question

Do the five main theorems of the Lean proof state what "the Riemann Hypothesis" and "GRH" mean? The task answers in three steps:

1. **What the announcement says.** It names both hypotheses but states neither (rows S1-a, S2-a, category `named, not stated`).
2. **How the formal statements are linked.** The compact edition states the same five theorems as the original archive (S2-b), and its RH theorem has Mathlib's proposition `RiemannHypothesis` as its type (S1-b).
3. **The code against a standard formulation.** RH is compared with Bombieri's official problem description (S1-c). GRH is compared with a fixed revision of the Wikipedia article (S2-c), because Bombieri's text names a generalized hypothesis but does not state GRH for Dirichlet L-functions.

## Sources

Every source was read in full from a copy whose SHA-256 is given here, and is paraphrased in the tables, not quoted.

| Prefix | Source | Version | Address |
|---|---|---|---|
| A | L. Alpöge, announcement | undated PDF, 4 pages; SHA-256 `3fc97784…eb8d`, 245,114 bytes | https://alpo.ge/remark.pdf |
| B | E. Bombieri, *Problems of the Millennium: the Riemann Hypothesis*, official problem description of the Clay Mathematics Institute | PDF of 2000, 11 pages; SHA-256 `1454b290…afa9`, 159,267 bytes | https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf |
| C | Wikipedia, *Generalized Riemann hypothesis*, section "Statement" | revision 1389230675, 2026-12-02 14:22 UTC | https://en.wikipedia.org/w/index.php?title=Generalized_Riemann_hypothesis&oldid=1389230675 |
| — | Formal sources: compact `src/Main.lean`; original archive `src/Statements.lean` and `src/Main.lean` | commits below | links in the table |

The full hashes are in the column `source_version`.

## Targets

| Name in the table | Repository | Version |
|---|---|---|
| original | `leanprover-community/riemann-hypothesis`, branch `original` | `40e56bab` |
| compact | `lsernau/grh-lean`, folder `grh-compact` | `72fead10` |
| Mathlib | `leanprover-community/mathlib4` | `56a005855ea17e0b0958f73ec801ae140b0a1679`, the commit pinned in the compact edition's `lake-manifest.json` |

The original archive pins a different Mathlib (`0df444a3`). Row S2-b says what was compared between the two.

## Result

| Number | Value |
|---|---|
| Check rows (statements) | 4 (2) |
| Coverage | 4/4 |
| Fidelity | 4/4 |
| Mismatches | 0 |
| Main-path share | n/a |

Verdicts: 2 `same`, 2 `equivalent`. Not scored: 2 `named, not stated` and 30 `basis (not scored)` rows. Each basis row holds one location that the reader columns cite (a Mathlib theorem or definition, or a line of the compact or original source), so that the checker confirms it.

| Row | Claim | Verdict | Where in the code |
|---|---|---|---|
| S1-a | Announcement: a proof of "the Riemann Hypothesis" | named, not stated | original `src/Main.lean:4` |
| S1-b | The compact RH theorem has Mathlib's `RiemannHypothesis` as its type | same | Mathlib `RiemannZeta.lean:185` |
| S1-c | Bombieri: every nontrivial zero of ζ has real part 1/2 | equivalent | Mathlib `RiemannZeta.lean:186` |
| S2-a | Announcement: the method resolves "the so-called Generalized Riemann Hypothesis" | named, not stated | original `src/Main.lean:10` |
| S2-b | The original archive states the same five theorems as the compact edition | same | compact `src/Statements.lean:3`, and rows S2-b-o1 to c5 |
| S2-c | Wikipedia: every nontrivial zero of L(s, χ), χ primitive, has real part 1/2 | equivalent | compact `src/Statements.lean:16` |

Mathlib paths are under `Mathlib/NumberTheory/`: `LSeries/RiemannZeta.lean`, `LSeries/DirichletContinuation.lean`, `LSeries/Nonvanishing.lean`, `Harmonic/ZetaAsymp.lean`, `DirichletCharacter/Basic.lean`, `MulChar/Basic.lean`.

## What the code states (reader mode, in brief)

- **RH.** For every complex s with ζ(s) = 0, s not one of −2, −4, …, and s ≠ 1: Re s = 1/2. Mathlib's ζ is a function on all of ℂ and has a value at s = 1, namely (γ − log 4π)/2. The extra hypothesis s ≠ 1 therefore excludes nothing, because ζ(s) ≠ 0 for Re s ≥ 1. Compared with Bombieri, whose ζ has a pole at 1, the statement is equivalent (S1-c).
- **GRH.** Three statements, for every N ≥ 1 and every Dirichlet character χ mod N: (a) L(s, χ) ≠ 0 for Re s > 1/2 and (χ, s) ≠ (trivial, 1); at χ trivial, s = 1 the statement says nothing; (b) zeros with 0 < Re s < 1 lie on Re s = 1/2; (c) the same for primitive χ. For primitive χ, (c) is equivalent to the article's statement about nontrivial zeros. The code also covers imprimitive χ in the strip, and gives the half-plane form (a). It says nothing for Re s ≤ 0, where imprimitive characters have extra zeros on Re s = 0, as the article itself notes (S2-c).

## How to check the Mathlib rows

Nineteen rows of tasks 005 and 006 point into Mathlib. To check them, put a Mathlib checkout at the pinned commit next to the other sources:

```
git clone https://github.com/leanprover-community/mathlib4 mathlib4
git -C mathlib4 checkout 56a005855ea17e0b0958f73ec801ae140b0a1679
```

The scripts look for `../mathlib4` by default (`--root mathlib=<dir>` in Python, `-Mathlib <dir>` in PowerShell). Without it these rows are UNVERIFIED, never FAIL. For this release they were checked against the six Mathlib files listed above, taken from GitHub at the pinned commit: all PASS.

## Not evaluated

- Whether the theorems are proved. That is the proof checker's work, not this task's.
- The definitions underneath `riemannZeta` (`hurwitzZetaEven`) and `DirichletCharacter.LFunction` (`ZMod.LFunction`) were not unfolded. The reader statements describe these functions through Mathlib theorems instead, as `reader_basis` says.
- The announcement also expects the Extended Riemann Hypothesis "with more time". None of the five theorems states it.
- Other standard formulations, for example in textbooks, were not compared.
