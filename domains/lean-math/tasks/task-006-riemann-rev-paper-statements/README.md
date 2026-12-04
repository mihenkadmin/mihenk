# task-006: the main statements in an AI-written paper (riemann-rev)

**Type:** exposition fidelity. **Checked:** 2026-12-03. **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım. **Layout:** format mihenk-v0, with the reader columns.

> **Source: written by Claude (title page). Same model family.** The paper was written by Claude, and these rows were checked by Claude. Agreement between the two may reflect shared habits rather than independent confirmation. A review by a person is especially welcome here.

## Why a separate task

Task-005 checks statements written by people. This source restates the main theorems in ordinary mathematical language, but it is AI-written, so its rows are exposition fidelity. Keeping them apart leaves task-005's numbers about statement fidelity only.

## Source

The riemann-rev reading project (repository `nasqret/riemann-rev`), *From three theorems on theta lifts to the critical line: layers 0 to 4 of the compact Lean formalization of RH and GRH, in ordinary mathematical language*. Working draft of 2 December 2026, not refereed. File `writeup/paper/paper.pdf` at commit `355129e968131d47c4fac183597587d4daf287c9` (edition 39), SHA-256 `77d43dbf76cb15a89db86d10e497856a092761cf2b93daf1eef98af0e481345f`, 373,698 bytes:
https://github.com/nasqret/riemann-rev/blob/355129e968131d47c4fac183597587d4daf287c9/writeup/paper/paper.pdf

Read in full: pages 1–7 (§1, §2), §8.1, and the rows of Appendix B for Theorem 1.1 to Corollary 1.3. Not read: §§3–7, the proof of Theorem 1.2, which is not needed to compare the statements.

## Target

Compact edition, `lsernau/grh-lean`, folder `grh-compact`, commit `72fead10`, which is the commit the paper names. One basis row points into Mathlib at `56a00585`.

## Result

| Number | Value |
|---|---|
| Check rows (statements) | 3 (3) |
| Coverage | 3/3 |
| Fidelity | 3/3 |
| Mismatches | 0 |
| Main-path share | n/a (compact edition) |

| Row | Paper | Verdict | Where in the code |
|---|---|---|---|
| T1.1 | Theorem 1.1 (RH) | same | `src/Main.lean:4` |
| T1.2 | Theorem 1.2, the statement (HP): no zeros for Re s > 1/2 | same | `src/Main.lean:8` |
| C1.3 | Corollary 1.3 (GRH in the strip 0 < Re s < 1) | same | `src/Main.lean:10` |

One more row, T1.2-b1, is a basis row: Mathlib's `MulChar.ne_one_iff`, which shows that the code's χ ≠ 1 is the paper's "not principal".

Corollary 1.3 covers only the strip 0 < Re s < 1, and so does the code's `DirichletLZerosOnLine` (compact `src/Statements.lean:12`). The corollary is therefore not a special case of a wider code statement. Neither paper nor code says anything for Re s ≤ 0.

The only differences in wording: the paper explains the clause s ≠ 1 of Theorem 1.1 by the conventional value of ζ at its pole, but does not say that the clause excludes nothing (task-005, row S1-c, shows that it excludes nothing).

## Not evaluated

- The rest of the paper (§§3–8) and the second paper of the same project (*The three theorems on theta lifts, one layer deeper*).
- Later editions of the paper. The project publishes new editions often; this table is for the file with the SHA-256 above.
