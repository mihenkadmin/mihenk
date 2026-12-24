# Mihenk

Mihenk is an open method for auditing the fidelity of human-language claims against machine-checkable sources (formal proofs, source code, tests).

*Mihenk* is Turkish for touchstone: the dark stone on which gold is rubbed to test its purity. Here the machine-checkable source is the touchstone. The human-language claims about it (papers, announcements, expositions, documentation) are the gold being tested.

Status: **v0.1.5**, 2026-12-05: v0.1 plus the first Mihenk Card (v0.1.1), task-004 (v0.1.2), reader mode with the first statement-fidelity task (v0.1.3), a "Related work" section, a wording correction and names-only search texts for the original archive (v0.1.4), and, in v0.1.5, trust test v1, an open measure whose answer key was fixed and fingerprinted before any run. One domain (Lean mathematics), one case study, six finished tasks, one card, two trust tests.

## Why

A formal proof is trusted because a machine checks it. People, however, read the human text: the theorem as stated in an announcement, a paper's summary of a lemma, an AI-written exposition. No machine checks that this text says what the code proves.

Mihenk does that check in a way anyone can repeat:
- every claim that has a counterpart in the source is linked to its exact location (file, line, commit); a claim without one is marked as such (for example `not found`);
- the verdict for each claim uses a fixed set of categories;
- a script re-checks every location and reports when the source has moved or changed;
- the reliability of the auditor is measured, not assumed.

## Three task types

| Task type | Question | Status |
|---|---|---|
| **Statement fidelity** | Does a human-written statement of a main result say exactly what the formal statement proves? | **first task in v0.1.3** |
| **Assumption fidelity** | What does the formal source assume (axioms, hypotheses, cited results), and does the text say so? v0 makes an inventory only; whether an assumption matches the cited paper in content is marked "not evaluated". | next |
| **Exposition fidelity** | Do longer write-ups (papers, notes, AI-generated expositions) describe the code correctly, statement by statement? | **in v0.1** |

A **Mihenk Card** is a one-page summary for each verified source: what it states, what it assumes, what a text scan found, which independent checks exist, and under what version and licence. Every field says *found*, *not found* or *not checked*, with date, version and source. The template is in [schema/](schema/). The first card describes [AxiomMath/erh-totally-real](domains/lean-math/cards/axiommath-erh-totally-real-c578e9b1.md), a Lean proof that rests on three axioms, one for each cited theorem.

## First case study: the Lean proof of RH and GRH

The first case study is the Lean 4 proof of the Riemann Hypothesis and of GRH for Dirichlet L-functions announced by Levent Alpöge ([remark.pdf](https://alpo.ge/remark.pdf)). The expositions written about it (notes, papers, outlines, forum posts, several of them AI-assisted) are checked statement by statement against the code.

| Source | Version |
|---|---|
| Original archive: `leanprover-community/riemann-hypothesis`, branch `original` | `40e56bab026552e089d7afcfeff08d2defb9c005` |
| Compact edition: `lsernau/grh-lean`, folder `grh-compact` | `72fead10` |
| Main-path data: James Shore, [rh-proof-dependencies](https://github.com/james-shore/rh-proof-dependencies), `decls.csv.gz` | v0.2.1 |

"Main path" means: used by the kernel proof terms of the five main theorems (Shore's column `in_cone`).

## In v0.1

All of it is in [domains/lean-math/](domains/lean-math/).

- **Three exposition-fidelity tasks**, 604 rows in total:

  | Task | Exposition | Check rows (statements) | Coverage | Fidelity | Mismatches | Main-path share |
  |---|---|---|---|---|---|---|
  | [task-001](domains/lean-math/tasks/task-001-window-step/) | One proof step (the Landau-type window step) in five expositions | 38 (33) | 100% | 100% | 0 | 27/27 |
  | [task-002](domains/lean-math/tasks/task-002-rubinstein-zeta-paper-v2/) | M. Rubinstein, zeta paper, v2 draft, Parts I–II | 130 (64) | 125/130 = 96% | 100% | 0 | 103/125 = 82% |
  | [task-003](domains/lean-math/tasks/task-003-rubinstein-rh-outline-v1.5/) | M. Rubinstein, rh-outline v1.5, Steps 1–4 and 15 | 52 (37) | 51/52 = 98% | 100% | 0 | n/a (compact edition) |

  **Reading the table.** *Fidelity 100%* means that none of the located statements contradicts the code. It does not mean that every statement matches the code word for word: 36 of the 214 located check rows are special cases of what the code proves, and many others are equivalent forms; each row says which. The four numbers are defined in [METHOD.md](METHOD.md) and computed by `scripts/mihenk_measure.py`.

  **About the row counts.** The 604 rows are of three kinds:
  - 220 *check rows*: one claim compared with one place in the code. Only these enter the four numbers.
  - 234 *companion rows*: they record the main-path value of a location, taken from Shore's dataset.
  - 150 rows that are not scored: notes, background facts, rows about the other edition.

  535 of the 604 rows point to a place, either a line of code or a record of the main-path dataset. The other 69 have no place by design, for example notes, background facts and `not found` rows.
- **A checker** (`scripts/check_table.py`, and `scripts/check_table.ps1` for Windows). It re-checks every row that points to a place (535 in these three tables) and gives PASS, MOVED, CHANGED, FAIL or UNVERIFIED. Each located row carries a fingerprint of its target line, so a moved line is told apart from a changed one.
- **Benchmark v0**, a trust test for AI auditors: 100 claims, half of them with planted errors, checked blind. See [domains/lean-math/benchmark/v0/](domains/lean-math/benchmark/v0/).
- **A data format** ([schema/](schema/)) that does not depend on the domain, and the Card template.
- **The first Mihenk Card** (added in v0.1.1): [AxiomMath/erh-totally-real](domains/lean-math/cards/axiommath-erh-totally-real-c578e9b1.md).
- **task-004** (added in v0.1.2), the first task in the new format: the scalars and "readings" of the arithmetic matrix system in D. Rui's outline, checked against the code. See [task-004](domains/lean-math/tasks/task-004-matrix-system-scalars/).
- **A way to take part** ([CONTRIBUTING.md](CONTRIBUTING.md)), including a role for mathematicians who do not read Lean.

## In v0.1.3

- **Reader mode.** Tables in format v0 now say what the code states, for a reader who does not read Lean: `reader_statement` (the code's statement in LaTeX, written from the code), `reader_difference`, `reader_basis` (definitions opened, theorems used, or our reading) and `reader_unfolds` (the definitions opened, with locations). Up to v0.1.2 the first two columns were named `statement_math` and `difference_math`; task-004 was converted. Writing its first row from the code showed that the row's line gives only the scalars of Definition 3.1, so the row was split: scalars `same`, finite dimension `same` (found at another line), non-zeroness `not searched`. See [schema/README.md](schema/README.md#reader-mode).
- **task-005, the first statement-fidelity task**: do the five main theorems state RH and GRH? The announcement names both hypotheses but states neither (new category `named, not stated`). Compared with Bombieri's official problem description, the code's RH is equivalent: Mathlib gives ζ a value at s = 1, and the extra hypothesis s ≠ 1 excludes nothing. Compared with a fixed Wikipedia revision, the code's GRH is equivalent for primitive characters and says more for imprimitive ones in the critical strip. The compact edition and the original archive state the same five theorems. See [task-005](domains/lean-math/tasks/task-005-rh-grh-statements/).
- **task-006**: the same statements in a paper of the riemann-rev reading project, written by Claude. 3 of 3 `same`. Because Claude checked Claude's text here, the rows carry a same-model-family warning. See [task-006](domains/lean-math/tasks/task-006-riemann-rev-paper-statements/).
- **Mathlib in the checker.** Rows can now point into Mathlib at the commit the compact edition pins. Every Mathlib theorem that a reader column cites has its own `basis (not scored)` row, so the checker confirms it.
- All 582 located rows of tasks 001–006 pass the checker.

## In v0.1.5

- **Trust test v1, an open measure** ([domains/lean-math/benchmark/v1/](domains/lean-math/benchmark/v1/)). 27 items from M. Rubinstein's outline of the shortened proof (Version 1.5.7, Steps 5–14): 16 FIND items, where the auditor finds the declaration in the compact edition itself, and 11 PAIR items, where a sentence comes with one declaration. The answer key was fixed before any run; only its SHA-256 is published. Dry runs used a separate made-up item. Anyone may run the test with their own auditor and publish the SHA-256 of their answer file before the key opens on 15 January 2027 (UTC; first announced as 15 February 2027); the file itself is published after. Our own runs follow the same rules, which are in the v1 README.

## Since v0.1.5 (not yet in a release)

- **task-007, provisional**: two of the three nodes of the reading blueprint `chrisflav/riemann-blueprint` that Riemann Statement a Day flagged, checked against the original archive (the third is left for later, see the task). 10 check rows: 3 `same`, 3 `equivalent`, 1 `special case`, 3 `mismatch`. The three mismatches are in the definition of Galois representations of polarized pairs, where the blueprint states a condition that differs from the Lean definition; they do not affect the formal proof. One of them (P3, the Hodge–Tate weights) was corrected from `equivalent` on 2026-12-12, after release; see the task's "Corrections after release". Not yet reviewed by a person. See [task-007](domains/lean-math/tasks/task-007-blueprint-rsad-three-nodes/).
- **task-008, provisional**: five of the 41 statement files that L. Alpöge released on 7 December 2026 (abc over ℚ, effective Roth, Mordell for plane curves, the Skolem problem, the extended Riemann hypothesis), compared with fixed standard sources and with the announcement. 5 check rows: 3 `special case` (the files state stronger, explicit forms), 1 `equivalent`, 1 `equivalent (inside another statement)`; no mismatch. The proofs have not been published; the task says nothing about whether the statements are true. Not yet reviewed by a person. See [task-008](domains/lean-math/tasks/task-008-alpoge-statements-pilot/).
- **Blind reader pilot 001**: the five main statements of the compact edition were put into plain language by a model of another family (ChatGPT) that had not seen our table, and the result was compared, without naming its source, with our `reader_statement`. Of the 7 differences recorded in the table, 3 were found in full, 2 in part and 2 not at all (both are things the formal statement does not say). No error in the translation; no false alarm that stood. The pilot brought out one ambiguous sentence in task-005, clarified in the same commit (rows S2-a and S2-c and the README's GRH item; verdict unchanged). It measures false alarms and workability, not error detection. See [pilots/blind-reader-001](domains/lean-math/pilots/blind-reader-001/).
- **task-009, provisional**: the first three definitions of a scan of the reading blueprint `chrisflav/riemann-blueprint` (local parameters, the weighted Chebyshev function, zero-freeness for primitive characters), checked against the original archive after a blind first pass by a separate agent. 17 check rows: 13 `same`, 2 `special case`, 2 `mismatch`. Both mismatches are in the definition of local parameters, where the text states two laws more broadly than the Lean definition (the type law for every local field instead of $\mathbb Q_g$ only, and twists by $|\det|^s$ for all $s$ instead of real $s$); they do not affect the formal proof. Further definitions wait until the v1 key opens. Not yet reviewed by a person. See [task-009](domains/lean-math/tasks/task-009-blueprint-definitions-first-batch/).
- **task-010, provisional**: five theorems of the same blueprint that use local parameters, in the order in which they build on each other (existence of local parameters, compatibility at depth-zero places, local–global compatibility at ramified places, and two existence theorems for Galois representations), checked against the original archive after a blind first pass by a separate agent. 18 check rows: 2 `same`, 3 `equivalent`, 3 `special case`, 10 `mismatch`. In each mismatch the text asks for more than the Lean statement, and none affects the formal proof. Two are fully inherited (LE1 from task-009, LG2 from task-007), four partly (CS2 from task-007 row P3 as corrected, with a larger gap here; CS3 from task-007 row P6 with one new element; PC2 from CS2; PC3 from CS3 and CS4), and four are new (DZ2, DZ3, CS4, CS5). CS2 and PC2 were corrected from `same` on 2026-12-12, after release; see the task's "Corrections after release". The proof sketches were read, without a score, for whether they rely on the broader definition; none does beyond its own statement. Not yet reviewed by a person. See [task-010](domains/lean-math/tasks/task-010-blueprint-theorems-local-parameters/).
- **task-011, provisional**: one theorem node of the same blueprint, Zelevinsky's classification by segments, which names 23 Lean declarations, checked against the original archive after a blind first pass by a separate agent. 12 check rows: 3 `same`, 4 `equivalent` (two of them inside another statement), 1 `special case`, 4 `mismatch`. In each mismatch the text asks for more than the Lean statement, and none affects the formal proof. One is partly inherited (GP3, from task-010 rows CS3 and CS4, with one new element on the Hodge–Tate weights; this element also bears on task-010 rows CS2 and PC2, corrected on 2026-12-12), and three are new (ZS5, ZS8, GP1). The text uses one term for two different representations attached to a segment; the task records which one each Lean statement uses. Not yet reviewed by a person. See [task-011](domains/lean-math/tasks/task-011-blueprint-zelevinsky-segments/).
- **task-012, provisional**: OpenAI's release of 12 December 2026 in `openai/math` (result family 384, a claimed proof of the extended Riemann hypothesis for Dedekind zeta functions): the paper, the catalogue entry and the scope page of the Lean formalization, checked against the five comparator statements after a blind first pass by a separate agent. 8 check rows: 3 `same`, 3 `equivalent`, 2 `special case`, no mismatch. The catalogue entry speaks of all Dirichlet $L$-functions where the comparator statement has primitive characters; in the critical strip the two say the same (row ER4). The task says nothing about whether the proofs are correct. The auditor is a model of Anthropic, a competitor of OpenAI; every verdict gives the file and line it rests on. Not yet reviewed by a person. See [task-012](domains/lean-math/tasks/task-012-openai-erh-384/).
- **task-013, provisional**: the first part of family 383 of the same release ("Diophantine problems"): strong Bombieri–Lang, the height bound off the geometric exceptional locus, Lang's geometric conjecture, and a bound for rational points on curves of genus at least two, checked against the two comparator statements on these topics after a blind first pass by a separate agent. 9 check rows: 1 `same`, 2 `equivalent`, 3 `equivalent (inside another statement)`, 1 `special case`, 2 `not found`, no mismatch. Not found: the catalogue entry's claim that, for curves of genus at least two, there is a bound on how many rational points they have that depends only on the genus and the field, which no comparator statement gives and which the scope page itself says Lean does not give (the paper derives it from its Theorem C through a published theorem); and Lang's geometric conjecture, which the scope page says Lean proves and which the solution module proves as a lemma, but no comparator statement states. The task says nothing about whether the proofs are correct. The auditor is a model of Anthropic, a competitor of OpenAI; every verdict gives the file and line it rests on. Not yet reviewed by a person. See [task-013](domains/lean-math/tasks/task-013-openai-383-bombieri-lang/).
- **task-014, provisional**: the second part of family 383 of the same release: the nine comparator statements on the abc conjecture over the integers (finiteness, the inequality with a constant, quality, an explicit threshold and multiplier, the least multiplier and its primitive recursive computation), checked after a blind first pass by a separate agent. 15 check rows: 7 `same`, 1 `equivalent`, 6 `special case`, 1 `not found`, no mismatch. The scope page matches the comparator statements throughout. The paper states its explicit threshold as a tower of six exponentials applied to $10^{15}(1+\lceil 1/\varepsilon\rceil)$; the code uses different, much smaller constants, so the paper's inequality follows (rows AB1, AB2, with our arithmetic). The computability statements are uniform in $\varepsilon$. The task says nothing about whether the proofs are correct. The auditor is a model of Anthropic, a competitor of OpenAI; every verdict gives the file and line it rests on. Not yet reviewed by a person. See [task-014](domains/lean-math/tasks/task-014-openai-383-abc/).
- **task-015, provisional**: six sentences of the scope page of family 379 of the same release (tensor geometry and arithmetic complexity) that its comparator table does not list: Euclidean prices over every field, the mean-width law, border circuits for the square grid, Hamiltonian cycle and the permanent, polynomial multiplication by integer circuits, and matrix multiplication with division, checked after a blind first pass by a separate agent. All six are proved in the solution modules, one of them (PM1) in part, none as a comparator statement: two by one theorem, two by one theorem and one step of ours, and two (Euclidean prices, the square grid) by a composition of theorems that is our inference, written out in the rows. For polynomial multiplication, the step to every field is stated in Lean only for a fixed operand. Against the comparator statements the 6 check rows are `not found`, so coverage is 0/6; coverage and fidelity count only comparator statements. No row finds a text that states something different from the code. The task says nothing about whether the proofs are correct. The auditor is a model of Anthropic, a competitor of OpenAI; every verdict gives the file and line it rests on. Not yet reviewed by a person. See [task-015](domains/lean-math/tasks/task-015-openai-379-solution-claims/).
- **task-016, provisional**: family 385 of OpenAI's update of 14 December 2026 (Beal's conjecture and powerful progressions), pinned to openai/math `d8a83e95`: the statements of Beal's conjecture and of Fermat's Last Theorem in the first paper, the scope page and the catalogue entry, against the two comparator statements, after a blind first pass by a separate agent. All five check rows on these two results are `equivalent` (for Fermat's Last Theorem after opening Mathlib's definition one level). The paper's sentence that, with equal exponents, the two statements are equivalent is not a comparator statement (`not found`); the solution folder proves Fermat's Last Theorem by applying Beal's conjecture with equal exponents, but does not state the implication as a theorem. Three further results that the catalogue lists (the Nagell–Ljunggren equation, the rational Catalan equation with signs, and the powerful-progression theorem behind the Erdős–Mollin–Walsh conjecture) are `not found` among the comparator statements and in the Lean files that we searched; the scope page itself says the main theorems of the other three papers are outside the formalization. Coverage is 5/9, fidelity 5/5, no mismatch. An outside report (A. Sutherland, MIT) states that the Lean kernel accepts the proofs and that they use only the three standard axioms; it leaves open whether the statements match the papers, which is the part this task checks. We did not reproduce it. The task says nothing about whether the proofs, Lean or paper, are correct. The auditor is a model of Anthropic, a competitor of OpenAI; every verdict gives the file and line it rests on. Not yet reviewed by a person. See [task-016](domains/lean-math/tasks/task-016-openai-385-beal/).
- All 808 located rows of tasks 001–016 pass the checker. The 21 rows of task-008 need the archive, unpacked next to the mihenk folder, the 51 located rows of tasks 012–015 a clone of `openai/math` at `0a7d702b`, and the 9 located rows of task-016 a second clone at `d8a83e95` and (for one row) the Mathlib clone `mathlib4-d13f23b7`; without them they are UNVERIFIED.

### A second domain, as a pilot (19 December 2026)

- **cite-001, provisional pilot** ([domains/citations/](domains/citations/)): citation fidelity, that is, whether a cited statement says what the citing sentence takes from it. 34 citations in four papers of `openai/math`, chosen by a mechanical rule, in two groups that are counted apart: 14 cite other papers of the same repository, 20 cite arXiv papers. After a blind first pass by a separate agent: 17 `same`, 2 `equivalent`, 8 `special case`, 7 `note: citation`; no `mismatch`, no `not found`. Every cited number was found on a statement of the kind the citation names; in the 27 scored rows the citing sentence does not attribute to the cited place more than it states. The task covers 34 selected citations, not the papers' bibliographies as a whole, and says nothing about whether any cited result or any proof is correct. The auditor is a model of Anthropic, a competitor of OpenAI; every verdict gives the file and line it rests on. Not yet reviewed by a person. See [cite-001](domains/citations/tasks/cite-001-openai-four-papers/). The numbers of the lean-math tasks above do not include this task.

### A development map (20 December 2026)

- **task-017, provisional** ([task-017](domains/lean-math/tasks/task-017-erh-development-map/)): a new kind of task, a development map (METHOD.md §3): two Lean developments of the extended Riemann hypothesis compared step by step, the readable edition of the release (`AndrewVSutherland/alpoge-anon-claude` at `d4095ec`, project 14) and `lsernau/abc-lean` (`6b1a33c1`), a later development that describes itself as a readable rewriting of the release's proofs, and that the README of `alpoge-anon-claude` (line 37, at `d4095ec`) calls a shorter rewriting of them. For 16 statements of abc-lean chosen by written rules (its five final theorems, the main statement of each step its README lists for the Riemann hypothesis, and the final chain) and ten declarations of the original's chain, the rows give the counterpart in the other development and how the two compare. 24 rows: 2 `same`, 6 `equivalent`, 2 `note: stronger in original`, 14 `note: same step, stated differently`. abc-lean's statement of the extended Riemann hypothesis has the text of the published statement; the rows are `equivalent` rather than `same` only because one Mathlib definition below the Dedekind zeta function (`Ideal.absNorm`) is written differently in the two Mathlib versions, with the same values on rings of integers. At most steps the two developments have statements that play the same part but are stated differently; for the lift (step 6(a)) the counterpart is an approximate form, found only at a third reading. The task says nothing about whether either proof is correct, and does not say whether the two are the same proof. The AI used to prepare this comparison is made by the company whose model was used to obtain the original proof, and one of the two developments is published under that company's copyright; every row gives the file and line it rests on. Not yet reviewed by a person. Its rows are not counted in the numbers of the tasks above; its 24 located rows need a clone of `alpoge-anon-claude` at `d4095ec`.

### A written account against the Lean development (20 December 2026)

- **task-018, provisional** ([task-018](domains/lean-math/tasks/task-018-liu-erh-theorem-analytic/)): statement fidelity for a written account of the ERH proof: B. Liu, *On a complete written proof of the Extended Riemann Hypothesis for Dedekind zeta functions* (Hexagon `2612.04369v1`, 19 Dec 2026, CC BY 4.0), against the readable edition of the release (`alpoge-anon-claude` at `d4095ec`, project 14). Fifteen statements chosen by written rules: the account's main theorem (Theorem 1.2, stated under its Input 1.1) and the first link of the chain named in its abstract (the Frobenius weights, the kernel, Input 1.1, and the lemmas of Part X with the two steps of the proof of Theorem 1.2). 3 `same`, 1 `equivalent`, 4 `equivalent (inside another statement)`, 3 `special case`, 4 `mismatch`; coverage 15/15, fidelity 11/15. The Lean development proves the theorem without the assumption, and proves the assumption itself, as two theorems combined in a proof (found at a third reading); its analytic route works one Frobenius class at a time. Four lemmas of Part X state more than their Lean counterparts (the Mellin multiplier, with holomorphy and no zeros, on the whole strip where the code has its closed form only for $\Re s>0$, together with its derivative at 0 and $b\ge0$; a lower start for $q$ relative to the $A$ of Input 1.1; a split prime for every exponent and an unconditional limit; a signed comparison with the rational sum). The second link of the chain is for task-019. The task says nothing about whether the account or the Lean proof is correct. The AI used to prepare it is made by the company whose model was used to obtain the Lean proof, and the account states that models from that company assisted in its preparation; every row gives the file and line it rests on. Not yet reviewed by a person. Its 19 located rows need a clone of `alpoge-anon-claude` at `d4095ec`.

## Next

- More Mihenk Cards for recent Lean proofs that rely on axioms.
- More statement-fidelity tasks, and assumption-fidelity tasks.
- Results of trust test v1, after the key opens on 15 January 2027 (UTC; first announced as 15 February 2027).
- A second domain, software documentation against source code and tests ([domains/software-docs/](domains/software-docs/), an idea for now).
- v0.2: a reader-mode site that shows each statement and each difference in the reader's notation, with the code details second. The `reader_*` columns are its data.

## How far to trust this

Every verdict in v0.1 was produced by an AI auditor (Claude, by Anthropic), directed and reviewed by one person. There has been no outside review. Trust rests on four things, all of which you can check yourself:

1. **Locations are mechanical.** The checker confirms every file:line and every main-path value from the sources. You do not need to trust our reading to confirm *where* a claim points.
2. **Verdicts are open.** Every row says what was compared and why the category was chosen. If you think a verdict is wrong, open a "Review a verdict" issue.
3. **The auditor was tested.** In benchmark v0 the AI auditor caught every planted error and raised no false alarms when it was given the code. That is the ceiling: v0 is too easy to tell good auditors from better ones. Its main lesson is that checking a claim is easy once the right place in the code is known, and that the real difficulty is finding that place. The test has a further weakness: its items and its key were written with Claude, the same model family as the auditor it tested. A harder test, trust test v1, was published on 5 December 2026 ([domains/lean-math/benchmark/v1/](domains/lean-math/benchmark/v1/)); its items and key were also written with Claude. The same caution applies to task-006, whose source was itself written by Claude, to task-007, whose source was flagged by readings made by Claude, and to task-008, whose source was obtained with heavy use of Claude.
4. **Versions are pinned.** The compact-edition tables are for `lsernau/grh-lean` at `72fead10`. The community line `leanprover-community/riemann-hypothesis` (branch `main`) has reorganized the code since then. Checked on 2 December 2026 against its commit `22d546e5` (2026-11-29), the 80 compact-edition rows of that day gave 0 PASS, 2 MOVED, 15 CHANGED and 63 UNVERIFIED (file no longer at the same path). Rows added later were not part of this check. The tables remain correct for the version they name, but their locations do not carry over; mapping them to the new line would be a separate task. The fingerprints are what make such drift visible.

## Running the scripts

Put this folder next to the sources:

```
any-folder/
  mihenk/
  riemann-original/              git clone --branch original https://github.com/leanprover-community/riemann-hypothesis riemann-original
                                 git -C riemann-original checkout 40e56bab026552e089d7afcfeff08d2defb9c005
  grh-compact/grh-compact/       git clone https://github.com/lsernau/grh-lean grh-compact
                                 git -C grh-compact checkout 72fead10
  shore/decls.csv.gz             release asset of tag v0.2.1 of james-shore/rh-proof-dependencies
                                 (sha256 bdfeae289f2db8b279816439049f26ba69ec993af2bab3b30d53340fe02493b9)
  mathlib4/                      optional, for the Mathlib rows of tasks 005-006:
                                 git clone https://github.com/leanprover-community/mathlib4 mathlib4
                                 git -C mathlib4 checkout 56a005855ea17e0b0958f73ec801ae140b0a1679
  openai-math/                   optional, for tasks 012–015 (the checkout below, `0a7d702b`): git clone https://github.com/openai/math openai-math
                                 git -C openai-math checkout 0a7d702ba75db81ba09de7600adeefcd637588c1
  openai-math-d8a83e95/          optional, for task 016, a second clone, kept apart from the first:
                                 git clone https://github.com/openai/math openai-math-d8a83e95
                                 git -C openai-math-d8a83e95 checkout d8a83e95f2784780115951f4e26343f0de305676
  mathlib4-d13f23b7/             optional, for the Mathlib rows of task 016 (the commit pinned by openai/math d8a83e95):
                                 git clone https://github.com/leanprover-community/mathlib4 mathlib4-d13f23b7
                                 git -C mathlib4-d13f23b7 checkout d13f23b723b8a846827a245b89c10fc7d3f11612
  alpoge-anon-claude/            optional, for task 017 (a development map):
                                 git clone https://github.com/AndrewVSutherland/alpoge-anon-claude alpoge-anon-claude
                                 git -C alpoge-anon-claude checkout d4095ece07abc1a29b3b774a14932f72dc158b13
```

Then, from the `mihenk` folder:

```
python3 scripts/check_table.py --quiet          # all tasks; or --csv <table>
python3 scripts/mihenk_measure.py               # the four numbers
```

Both commands cover the lean-math domain. For the citations pilot add `--domain citations` to either; its targets are listed in the task README.

On Windows without Python:

```
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\check_table.ps1 -Quiet
```

The PowerShell checker covers the lean-math domain only.

Other paths can be given with `--root original=<dir>` (Python) or `-Original <dir>` (PowerShell); likewise `compact`, `mathlib`, `openai` and `dataset` (`-Compact`, `-Mathlib`, `-OpenAI`, `-Decls`). Without a Mathlib checkout the 19 Mathlib rows are UNVERIFIED, never FAIL. The run then ends with exit code 3 (a located row was not checked), or with 1 if a row FAILED or CHANGED. Exit code 0 means that every located row was checked and none FAILED or CHANGED. All scripts only read the sources.

## Data format

The format is open and documented, and anyone may use it. It is described in [schema/README.md](schema/README.md). The v0.1 tables are in the earlier "legacy v0" layout, which the checker also reads.

## Related work

Nearby work, described in our words, with the place where we read each point. All were read on 2026-12-04, at the versions given.

Checking formal statements against what they are meant to say:

- **claimcheck** (M. Amster, O. An, H. Baker, F. Graciolli, S. Henniger, N. Amin; [arXiv:2610.17358v1](https://arxiv.org/abs/2610.17358v1), 12 Oct 2026). A model that is not shown the requirement translates the formal artifact back into English, and a second model compares that text with the requirement (§3). The benchmark has 3,234 rows in Dafny, Lean 4, Isabelle and Rocq (abstract, §1.1; its design in §2). Code: [metareflection/claimcheck](https://github.com/metareflection/claimcheck).
- **ProofPatch** (X. Che, D. Xu, J. Xiang, T. Khan; [arXiv:2611.01357v1](https://arxiv.org/abs/2611.01357v1), 31 Oct 2026). Stores reviewers' decisions about Lean statements together with fingerprints of the statement as Lean elaborates it and of the definitions it depends on, so that a change sends the decision back for review (§3.1–§3.4). It works through a running Lean process (§6). A preprint, not yet peer-reviewed.
- **ProofNetVerif and RLM25** (A. Poiroux, G. Weiss, V. Kunčak, A. Bosselut; [arXiv:2406.07222v3](https://arxiv.org/abs/2406.07222v3), 29 Oct 2025). ProofNetVerif has 3,752 formal–informal pairs with human labels of semantic equivalence, for testing equivalence metrics (§3.1, "ProofNetVerif: Benchmarking Metrics"). RLM25 has 619 pairs from six research-level formalisation projects (§4.1).

Maps between texts and the Lean proof of RH and GRH:

- **riemann-rev** (B. Naskręcki; [commit 7d231022](https://github.com/nasqret/riemann-rev/tree/7d231022886011f7d0adfd2a79a36f97646dcb61), 3 Dec 2026). A write-up of the compact edition in which each proof step is shown with the Lean lines it renders, and a program checks those excerpts against the source (README, line 37). task-006 checks one of its papers.

## Contributions to other projects

- **Field-level main-path check.** Shore's `cone-decls` list names structures but not their fields, so it cannot say whether a field such as `Ranks.k_even` is on the main path. We used Shore's constants file (`constants.csv.gz`) to check fields one by one. Our pointer to James Shore's constants file is used in Triade Labs' dependency checks ([METHOD.md, line 40](https://github.com/Triade-Labs/grh-structural-analysis/blob/8c9836fe2b1827e92fdb025cb6fe48ee8147f58e/METHOD.md#L40)). Discussion on the G.R.H. Polymath Zulip: [report](https://rh-polymath.zulipchat.com/#narrow/channel/658828-overall-structure/topic/An.20outline.20of.20the.20shorter.20lean.20proof/near/644522390), [confirmation by Triade Labs](https://rh-polymath.zulipchat.com/#narrow/channel/658828-overall-structure/topic/An.20outline.20of.20the.20shorter.20lean.20proof/near/644547440).

## Authorship and licences

Mihenk is AI-assisted and human-directed. The checks, tables and scripts were produced with Claude (Anthropic). The method, the decisions and the review are by **Cengiz Yıldırım** (GitHub [mihenkadmin](https://github.com/mihenkadmin); [G.R.H. Polymath Zulip](https://rh-polymath.zulipchat.com/#user/1244689)).

- Documents and data: [CC BY 4.0](LICENSES/CC-BY-4.0.txt).
- Scripts: [MIT](LICENSES/MIT.txt).
- Short excerpts from the sources keep their own terms. See [LICENSE.md](LICENSE.md) and [NOTICE](NOTICE).

Issues and pull requests are welcome. Whether a contribution is accepted is at the maintainer's discretion; see [CONTRIBUTING.md](CONTRIBUTING.md).
