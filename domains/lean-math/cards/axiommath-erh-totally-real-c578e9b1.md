# Mihenk Card: AxiomMath/erh-totally-real

| | |
|---|---|
| Target | [AxiomMath/erh-totally-real](https://github.com/AxiomMath/erh-totally-real) |
| Version | `c578e9b1b80b7d649bde82eb8f0ff02d176ae301` (2026-11-29, "Publication of files"; the only commit at card date) |
| Card date | 2026-12-02 |
| Card by | Claude (Anthropic), directed by Cengiz Yıldırım |
| Card format | mihenk-card-v0 |

## Summary

- **Claim:** the Dedekind zeta function of every totally real field (and certain L-functions over totally real and CM fields) has no zeros with real part greater than 1/2, conditional on three cited theorems.
- **Assumptions:** exactly three `axiom` declarations, all in `external.lean`, one for each cited theorem. Our text scan found no other axiom, and no `sorry`, in the project or in its proof-specific dependency.
- **Others' checks:** an independent build and axiom audit (issue #2) reports the same three axioms and nothing else. This was reported, not reproduced by us.
- **Open:**
  - no Comparator setup for the seven theorems;
  - the statements use the project's own L-function definitions;
  - whether the axioms say what the cited theorems say has not been evaluated here;
  - a documentation file contradicts `external.lean` (note N1).

## 1. Claim and statement

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Human-language claim | found | Repository description: a Lean 4 proof of the extended Riemann hypothesis for Dedekind zeta functions of totally real fields, conditional on three published theorems. README, "Main results": seven theorems, each giving nonvanishing in the half-plane 1/2 < Re s, for totally real fields, CM fields, and fields with a central complex conjugation. The paper `hexagon:2611.01389v1`, cited in issue #2, was not read. | README at `c578e9b1` | 2026-12-02 |
| Formal statements | found | `main.lean`, namespace `LiteratureERH`: `totallyReal_normTwist` (35), `totallyReal_poleRemovedZeta` (43), `totallyReal_uniformSign` (50), `cm_normTwist` (61), `cm_poleRemovedZeta` (70), `centralConj_normTwist` (77), `centralConj_poleRemovedZeta` (87). Helper theorems in the same file: `dyadicInput` (22), `arithmeticInputs` (30). | our reading | 2026-12-02 |
| Are the statements written in the base library's terms? | not found | They use project definitions: `entireRayHeckeL`, `normRayClassChar`, and `DedekindZetaZeroFree.RayClassCharacter` (from the dependency). `lean/Statements.lean` holds only the four Dirichlet L-function statements of the GRH proof that the project builds on, not these seven. | our reading | 2026-12-02 |
| Statement fidelity | not checked | Whether `entireRayHeckeL` is the usual L-function, with the principal pole removed as the README says, needs reading its definition. That is a statement-fidelity task. | — | — |
| Comparator setup in the repository | not found | No `Challenge.lean` or `comparator.json` in the file list at `c578e9b1`. The dependency DedekindZetaZeroFree does have one, for its own two theorems (see 3). | our reading of the file tree | 2026-12-02 |
| Comparator run | not found | None found for the seven theorems. | — | 2026-12-02 |

## 2. Assumptions

### 2a. Inventory

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| `axiom` declarations in the project's own files | found: 3 | `external.lean:40`, `:60`, `:84`. No other file declares one, as the README says. | our text scan (2,613 files) | 2026-12-02 |
| `axiom` declarations in proof-specific dependencies | not found: 0 | DedekindZetaZeroFree, including its vendored class-field-theory library (5,528 files). | our text scan | 2026-12-02 |
| Their Lean statements | found | `External.averagedColmez` (`:40`): for every totally real number field `k`, `ERHLiteratureInputs.AveragedColmez k`.<br>`External.dkswDyadicUnits` (`:60`): for every CM number field `E` with an algebra map to `New.Ω` and every `b : ℕ`, `ERHLiteratureInputs.DKSWDyadicUnits E b`.<br>`External.dasguptaKakde` (`:84`): for an odd prime `ℓ`, a CM field `E` with `New.HasUnitSubStar E`, and a datum `D : New.OddPart.SelmerLayer.LayerRibetDatum`, `ERH.LiteratureInputs.DK13LayerStatement D`. | our reading | 2026-12-02 |
| Cited work and theorem, for each | found | `averagedColmez`: X. Yuan, S.-W. Zhang, *On the averaged Colmez conjecture*, Ann. of Math. 187 (2018), no. 2, 533–638, Theorem 1.1; the 2023 erratum is consulted.<br>`dkswDyadicUnits`: S. Dasgupta, M. Kakde, J. Silliman, J. Wang, *The Brumer–Stark conjecture over Z*, arXiv:2310.16399v1, Theorem 1.1 (printed page 4, with equation (3)).<br>`dasguptaKakde`: S. Dasgupta, M. Kakde, *On the Brumer–Stark conjecture*, Ann. of Math. 197 (2023), no. 1, 289–388, Theorem 1.3, equation (6); the text was checked in the authors' PDF of 15 February 2022, page 6. | `external.lean` doc comments | 2026-12-02 |
| Does the cited work exist? Does it contain the cited theorem? | found (with limits) | Yuan–Zhang: the Annals page matches (title, volume, issue, pages). Theorem 1.1 exists in the arXiv version (1507.06903, dated 27 July 2015), as an averaged formula for Faltings heights over CM types. The numbering of the published version was not checked.<br>DKSW: arXiv v1 (25 Oct 2023) exists, and Theorem 1.1 (§1.1) exists. The printed page was not confirmed from the extracted text.<br>Dasgupta–Kakde: the Annals page matches. In the authors' PDF of 15 February 2022, Theorem 1.3 with equation (6) is on page 6.<br>Issue #1 (2026-11-29) reports the same three checks. | our reading of the papers' pages and PDFs | 2026-12-02 |

### 2b. Content

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Does each axiom say what the cited theorem says? | not evaluated | | — | 2026-12-02 |
| Evaluations by others | found | Issue #1 (OrganeticSphere, 2026-11-29) reports that the formula in `AveragedColmez.lean` matches Theorem 1.1 of the arXiv version of Yuan–Zhang, including the d(E/F)·d(F) term.<br>Issue #2 (MJIFmc, 2026-11-30) states that it does not check whether the axioms transcribe the printed statements faithfully.<br>Joseph Richey (G.R.H. Polymath Zulip, 2026-11-30) compares which cited results AxiomMath's formalization needs with those of B. Liu's write-up. Liu's route needs no averaged-Colmez input. For Brumer–Stark at ℓ = 2 both rely on DKSW. For odd ℓ, Liu's write-up cites other results (Wiles; Kolster–Do–Fleckinger) instead of Dasgupta–Kakde. This compares the inputs; it is not a check of the axioms' content. | links in Sources | 2026-12-02 |

## 3. Dependencies

| Dependency | Group | Repository and pinned commit | Imported? | Scanned? |
|---|---|---|---|---|
| Lean 4 | general | `leanprover/lean4:v4.36.0` | yes | no (general library) |
| Mathlib | general | `leanprover-community/mathlib4` `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` | yes | no (general library) |
| batteries, aesop, Qq, ProofWidgets4, import-graph, LeanSearchClient, plausible, Cli | general (Mathlib's dependencies) | pinned in `lake-manifest.json` | through Mathlib | no (general library) |
| TauCeti | general library downstream of Mathlib | `TauCetiProject/TauCeti` `d91980bdc255e6e50506be147ad9bcb88eb9fcc0`, required by DedekindZetaZeroFree | **no**: no file of the project or of DedekindZetaZeroFree imports it (our import scan of all 8,141 files). This agrees with issue #2, whose build compiled 8,120 non-Mathlib modules, none of them from TauCeti. | no. A partial scan (8,890 of 33,923 files, no hits) was stopped once it was clear that TauCeti is not imported. |
| DedekindZetaZeroFree | proof-specific (AxiomMath) | `AxiomMath/DedekindZetaZeroFree` `15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4`, Apache-2.0. A formalization of the Cureton–Thorner zero-free region Re s > 31/32. Its README says it uses only the three standard axioms. It has its own Comparator setup: `Challenge/DedekindZetaChallenge.lean`, `Solution/`, and `comparator.json`, which permits only the three standard axioms. | yes (41 import lines) | **yes** (3,870 files) |
| FiniteAbelianGlobalReciprocityv2 (class-field-theory) | proof-specific (vendored) | Copied into DedekindZetaZeroFree at `vendor/class-field-theory`, with compatibility changes; upstream is named in DedekindZetaZeroFree's README. Its own dependencies are Mathlib and Mathlib's dependencies only. | yes (`ClassFieldTheory`, 2 import lines in the project) | **yes** (1,658 files) |

## 4. Text scan

Comments (block, doc and line) and string literals are removed before matching; patterns are matched as whole words.

| Pattern | Project (2,613 files) | DedekindZetaZeroFree (3,870 files) | vendored class-field-theory (1,658 files) |
|---|---|---|---|
| `sorry` | 0 | 2: `Challenge/DedekindZetaChallenge.lean:32` and `:41`. This file states the dependency's two theorems with `sorry` on purpose, for Comparator. No file of the project imports it. | 0 |
| `admit` | 0 | 0 | 0 |
| `axiom` | 3: `external.lean:40`, `:60`, `:84` | 0 | 0 |
| `native_decide` | 0 | 0 | 0 |
| `unsafe`, `implemented_by` | 0 | 0 | 0 |
| other kernel shortcuts: `sorryAx`, `ofReduceBool`, `debug.skipKernelTC`, `extern` | 0 | 0 | 0 |

Scan: a browser script that downloaded every Lean file at the pinned commits from raw.githubusercontent.com on 2026-12-02. Text scan only: nothing was compiled. Issue #2 reports a similar scan of the main repository with the same result.

## 5. Published axiom report

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Axiom report by the authors | found (statement only) | The README states that each public theorem depends on the three axioms and the three standard ones, and on nothing else, and it gives the `#print axioms` command. No raw output is in the repository. `docs/averaged-colmez.md` says that an exact final axiom report is "recorded separately when complete". | README, docs | 2026-12-02 |
| Axiom report by others | found | Issue #2 (MJIFmc, 2026-11-30) reports `#print axioms` for all seven theorems: `[propext, Classical.choice, External.averagedColmez, External.dasguptaKakde, External.dkswDyadicUnits, Quot.sound]`, with no `sorryAx`. It also reports that the dependency's two main theorems use only the three standard axioms. Raw output is linked from the issue. Reported, not reproduced by us. | issue #2 | 2026-12-02 |
| Standard axioms | found | `propext`, `Classical.choice`, `Quot.sound` | issue #2; README | 2026-12-02 |
| **Other axioms** | found | **`External.averagedColmez`, `External.dasguptaKakde`, `External.dkswDyadicUnits`** | issue #2; README; our text scan | 2026-12-02 |

## 6. Independent checks

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Builds or kernel replays by others | found | Issue #2: `lake build LiteratureInputs` succeeded at `c578e9b1` with the pinned toolchain. It took 4 h 21 min on 32 cores and 62 GB. One module needed about 55 GB of memory at peak. Reported, not reproduced by us. | issue #2 | 2026-12-02 |
| Other audits | found | Issue #1: citations checked, documentation inconsistency reported (N1). Issue #2: build, axiom audit and text scan. Pull request #3 (open at card date) proposes a fix for N1 and one more lemma. | GitHub issues | 2026-12-02 |
| Mihenk tasks on this target | not found | none yet | — | 2026-12-02 |

## 7. Version and licence

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Toolchain | found | `leanprover/lean4:v4.36.0`; Mathlib `fc4f59e5`. | `lean-toolchain`, `lake-manifest.json` | 2026-12-02 |
| Licence | found | Apache-2.0 (`LICENSE`). The `NOTICE` file is the one of the GRH readable edition it builds on (Copyright 2026 Anthropic, PBC). The README credits Levent Alpöge's GRH proof and its readable edition. | repository files | 2026-12-02 |

## 8. Notes

- **N1. Documentation contradicts the code.** `docs/averaged-colmez.md` says that the repository introduces no global axiom asserting `AveragedColmez`. `external.lean:40` declares exactly such an axiom. Issue #1 reported this and issue #2 confirmed it. Pull request #3 proposes a fix (open at card date). Our reading agrees. It does not change the axiom inventory.
- **N2. "Three published theorems".** The repository description says the proof is conditional on three *published* theorems. One of them (DKSW, arXiv:2310.16399v1) is a preprint. We found no journal version in a quick search on 2026-12-02. Issue #2 makes the same remark.

## Sources

- Repository and files at `c578e9b1`: https://github.com/AxiomMath/erh-totally-real/tree/c578e9b1b80b7d649bde82eb8f0ff02d176ae301
- Dependency: https://github.com/AxiomMath/DedekindZetaZeroFree/tree/15f9d0d31f2336fbc38f8c111e8d3b46e337bfe4
- TauCeti: https://github.com/TauCetiProject/TauCeti/tree/d91980bdc255e6e50506be147ad9bcb88eb9fcc0
- Issue #1: https://github.com/AxiomMath/erh-totally-real/issues/1
- Issue #2: https://github.com/AxiomMath/erh-totally-real/issues/2
- Pull request #3: https://github.com/AxiomMath/erh-totally-real/pull/3
- Yuan–Zhang, Annals: https://annals.math.princeton.edu/2018/187-2/p04 ; arXiv: https://arxiv.org/abs/1507.06903
- Dasgupta–Kakde, Annals: https://annals.math.princeton.edu/2023/197-1/p05 ; authors' PDF: https://sites.math.duke.edu/~dasgupta/papers/Brumer-Stark.pdf
- DKSW: https://arxiv.org/abs/2310.16399v1
- J. Richey, G.R.H. Polymath Zulip, *Extensions of the proof* › *Hecke characters over totally real fields*, 2026-11-30: https://rh-polymath.zulipchat.com/#narrow/channel/658554-Extensions-of-the-proof/topic/Hecke.20characters.20over.20totally.20real.20fields/near/644607416
