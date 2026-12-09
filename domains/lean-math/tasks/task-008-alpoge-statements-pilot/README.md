# task-008: five of L. Alpöge's 41 statement files (pilot)

> **Five of the 41 statement files are checked here. Each states the standard form of its theorem or conjecture; three of them (abc, Roth, Mordell) state stronger, explicit forms, and the Skolem file adds further claims. The proofs have not been published and were not checked; this table says nothing about whether any of these statements is true.**
>
> **Provisional**, not reviewed by a person. Every verdict was made by Claude (Anthropic); the announced results were obtained with heavy use of Claude, by the announcement's own account, so auditor and author share a model family.

## What is checked

On 7 December 2026 L. Alpöge announced, in a post on X, eight results obtained with an unnamed colleague, and released an archive of 41 Lean files that state theorems without proofs. This task checks **five** of the 41 files (statement fidelity, see [METHOD.md](../../../../METHOD.md)):

| File | Compared with |
|---|---|
| AbcInequalityRationals | abc conjecture (Wikipedia, form with a constant) |
| EffectiveRoth | Roth's theorem (Wikipedia) |
| MordellPlaneCurves | Faltings's theorem (Wikipedia); Conjecture (EM) of Fan and von Känel, as a reading note |
| SkolemProblem | Skolem problem (Wikipedia) |
| ExtendedRiemannHypothesis | Extended Riemann hypothesis (Wikipedia) |

For each file there are two comparisons: with a standard statement taken from a fixed source, and with the announcement item it seems to belong to. The announcement names results and gives no formulas, so its rows are `named, not stated`; they record whether the qualifiers of the post ("effective", "uniform", "over number fields", "best possible to first order") have a counterpart in the file. Which item goes with which file is our reading; the post does not say.

Every row also answers: can the statement be true for an empty reason (hypotheses that nothing satisfies, a definition that makes it trivially true)? For the five files the answer is no; the reasons are in the rows.

## Sources

| | Source | Version | Address |
|---|---|---|---|
| Target | L. Alpöge, `statements_only.tar.gz` | served 7 Dec 2026; 69,913 bytes; SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, computed twice by independent means and equal to a value shared publicly by others on 8 Dec 2026 | https://alpo.ge/statements_only.tar.gz; Wayback copy of 8 Dec 2026 00:02:53 UTC, the same 69,913 bytes and SHA-256: https://web.archive.org/web/20261208000253/https://alpo.ge/statements_only.tar.gz (the home page https://alpo.ge/, which does not link the archive: https://web.archive.org/web/20261208035457/https://alpo.ge/) |
| Announcement | L. Alpöge, post on X | 7 Dec 2026 23:21 UTC; read from a screenshot taken 9 Dec 2026, SHA-256 `4d9590fa…d36e`; paraphrased | https://x.com/__alpoge__/status/2130080183470411888 |
| Standard | Wikipedia: *abc conjecture* rev. 1389250001; *Roth's theorem* rev. 1377938016; *Skolem problem* rev. 1389993145; *Extended Riemann hypothesis* rev. 1389450817; *Faltings' theorem* rev. 1385958980 | each the last revision before the announcement; SHA-256 of each raw wikitext in the table | `https://en.wikipedia.org/w/index.php?oldid=…` |
| Standard | S. Fan, R. von Känel, *Rational points and rational moduli spaces* | arXiv:2501.17155v2 (24 Feb 2025); PDF SHA-256 `69b483a3…1eb2` | https://arxiv.org/abs/2501.17155v2 |

Standard sources are taken from their last version **before** the claim under review: by 8–9 December 2026 the current Wikipedia articles on abc and on the Skolem problem had sections about this announcement.

Some rows cite Mathlib definitions. The archive names no Lean or Mathlib version (no `lean-toolchain`, no `lakefile`); Mathlib was read at master `9f5e3ee2890d150b4b0cd169c90365256c03287b` (7 Dec 2026 22:04 UTC), the last commit before the announcement. These citations are in comments, not in checked rows.

## Licence of the target

The archive carries no licence. The Lean files are therefore **not** in this repository, and the table contains no code text: only file, line, declaration name and our own summaries (needles are declaration names with their keyword). To run the checker, download the archive, check its SHA-256, and unpack it into a folder `alpoge-statements` next to the `mihenk` folder; then `python3 scripts/check_table.py --csv domains/lean-math/tasks/task-008-alpoge-statements-pilot/table.csv`, or on Windows `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\check_table.ps1 -Csv domains\lean-math\tasks\task-008-alpoge-statements-pilot\table.csv`.

## Results

| Rows | Check rows | Coverage | Fidelity | Mismatches | Main-path share |
|---|---|---|---|---|---|
| 21 | 5 | 5/5 | 5/5 | 0 | n/a |

- Standard: abc, Roth and Faltings: `special case` (the files give explicit, computable bounds, which are stronger than the standard statements; the sources describe such effective forms as open). Skolem: `equivalent (inside another statement)`, as the first of seven parts of the file's Statement; the other six parts add further claims, among them a decision procedure for the positivity problem, which the announcement does not name (row S1-n1). ERH: `equivalent`, for every number field.
- Announcement: five rows `named, not stated`.
- Conjecture (EM): a `note: reading` (row M1), not counted. Its "geometric genus ≥ 2" also covers reducible curves whose components all have genus ≥ 2; the file asks for a curve irreducible over the algebraic numbers. For those it gives a much stronger bound than (EM). This is not an error in the file: (EM) is not claimed by the announcement.
- No file uses an `axiom` or `opaque`; the only `sorry` in each is the missing proof.

## Limits

- **Five files, not chosen at random.** When they were chosen, the auditing chat had seen a summary of M. Rubinstein's description of the 41 files (https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/, Draft 0.5, 7 Dec 2026), and MordellPlaneCurves was proposed by a chat that had read that page. The results say nothing about the other 36 files, which were **not searched**.
- **Blind first pass.** The standard and announcement rows were first made by a separate Claude agent, started empty, that was given only the five files, the fixed sources and nine Mathlib files, and was told not to open anything else or use the web. That it did not is its own statement; its tool log could not be inspected. Follow-up checks of definitions were made afterwards by the auditing chat, not blind.
- **No compilation.** Verdicts rest on reading and are provisional. Two readings that matter were made without a compiler: the division 1/(n+1) in AbcInequalityRationals is real (its argument has type ℝ), and x/y in EffectiveRoth is a real ratio.
- **From memory.** Nat.primeFactors, Nat.Coprime, Irreducible, Polynomial.aeval and the Denumerable instance on ℤ were not opened in Mathlib; rows that depend on them say so. We see no way in which they could make a statement vacuous.
- **One auditor, one model family**, as above.
- **No overlap with trust test v1.** The declaration names (full and last component) and files of this task were compared with the answer key of trust test v1 before release: no common name, last component or file, so this task gives away no answer of that test.
