# Mihenk data format v0

The format is open and documented, and anyone may use it. It does not depend on the domain: the same columns serve a Lean proof, a code base or a test suite. Domain-specific values (such as which dataset gives main-path data) are described in `domains/<domain>/README.md`.

There are two kinds of file:
- a **claims table** (CSV) for each task: one row per check (see METHOD.md §4);
- a **Mihenk Card** (Markdown, with a JSON twin) for each verified target.

## Claims table

UTF-8, comma-separated, one header row. An empty table with all columns is in [claims_template.csv](claims_template.csv).

| Column | Required | Content |
|---|---|---|
| `claim_id` | yes | Unique within the table. Sub-rows of one claim: `-a`, `-b`, … Companion rows: the id of their row plus a suffix (lean-math: `-shore`). |
| `source_document` | yes | Author and title of the source, with an address (URL). |
| `source_version` | yes | Version or date of the source, as it identifies itself. |
| `source_location` | yes | Page, section, equation, theorem number, or message link. |
| `claim_text` | yes | The claim, **in our own words**. No long quotations. |
| `statement_math` | for mathematics | The claim in LaTeX, in our own words. |
| `target_work` | yes | The target, for example a repository and folder. |
| `target_version` | yes | Commit or release of the target. |
| `target_file` | if located | Path relative to the target's root, with `/`. |
| `target_line` | if located | Line number, starting at 1. |
| `target_name` | if any | Name of the declaration, function or test. |
| `needle` | if located | A short exact text that occurs on the target line (dataset rows: the record's key). |
| `fingerprint` | if located | Written by `check_table.py --fill-fingerprints` (METHOD.md §7). |
| `checked_claim` | if located | What the script verifies, in one sentence. |
| `verdict` | yes | A category of METHOD.md §3. |
| `difference_math` | for mathematics | How the claim and the target differ, in LaTeX, in our own words. Empty if they are the same. |
| `comment` | no | Anything else: the reasoning, a reference, a review note. |
| `location_check` | yes | `mechanical (line)`, `mechanical (dataset)` or `none`. |
| `verdict_basis` | yes | `mechanical`, `reading` or `n/a`. |
| `auditor` | yes | Who checked. If an AI helped, the AI and the person who directed it. |
| `checked_on` | yes | Date of the check, YYYY-MM-DD. |
| `format` | yes | `mihenk-v0`. |

`statement_math` and `difference_math` are the data of the planned "mathematician mode" view: each statement and each difference shown in mathematical language, with the code details second.

### Legacy format (v0)

The three v0.1 tables (`domains/lean-math/tasks/`) were made before this format and carry `format = legacy-v0`. Their columns:

| Legacy column | Format v0 column |
|---|---|
| `id` | `claim_id` |
| `source` | `source_document` + `source_version` + `source_location`, in one text |
| `claim_text` | `claim_text`, **empty** in legacy tables: the claim is described in `source` and `comment` |
| `edition` | `target_work` + `target_version`, in one text |
| `file`, `line` | `target_file`, `target_line` |
| `needle`, `fingerprint`, `checked_claim`, `comment` | same |
| `category` | `verdict` |
| `location_check`, `verdict_basis`, `auditor`, `checked_on`, `format` | same |

Legacy tables have no `statement_math`, `difference_math` or `target_name`. Task-001 has extra columns, described in its README. The scripts read both layouts.

### Mapping to Triade Labs' `claims.csv`

Triade Labs' [grh-structural-analysis](https://github.com/Triade-Labs/grh-structural-analysis) keeps its checks in `verify/claims.csv` with the columns `id, archive, path, line, check, pattern, fq_name, level, automated, verified_predicate, interpretation, source`.

| Mihenk | Triade |
|---|---|
| `claim_id` | `id` |
| `target_work` + `target_version` | `archive` |
| `target_file` | `path` (Triade's paths start below `src/`) |
| `target_line` | `line` |
| `needle` | `pattern`. Mihenk: the text occurs anywhere on the line. Triade `decl_at_line`: the line begins a matching declaration. |
| dataset row (lean-math: `target_file = decls.csv.gz`, name in `needle`) | `check = in_dataset` with `fq_name`. Triade checks `cone-decls`; Mihenk checks `in_cone` in `decls.csv.gz`. |
| `checked_claim` | `verified_predicate` |
| `comment` | `interpretation` |
| `source_document` + `source_location` | `source` |

Not mapped: Triade's `level` and `automated`; Mihenk's `verdict`, `difference_math`, `fingerprint`, `location_check`, `verdict_basis`. Both projects give script verdicts named PASS / FAIL / UNVERIFIED.

## Mihenk Card

One card per verified target (for example one Lean proof at one commit). Template: [card_template.md](card_template.md), with the same fields in [card_template.json](card_template.json). First card: [AxiomMath/erh-totally-real](../domains/lean-math/cards/axiommath-erh-totally-real-c578e9b1.md).

Every field has a status:

| Status | Meaning |
|---|---|
| `found` | The thing was looked for and found. The field gives the value and its evidence. |
| `not found` | It was looked for and is not there. The field says how it was looked for. |
| `not checked` | It was not looked for. |

Every field also carries the date, the version of the target and the source of the information (our own scan, a published result, a statement by the authors).

Dependencies are split into two groups. **General libraries** (the Lean core, Mathlib and Mathlib's own dependencies) are not scanned, and the card says so. **Proof-specific dependencies** (written for this proof or its line of work, including vendored copies) are found from the lake manifest with owner, repository and pinned commit, followed recursively, and scanned like the project; one that cannot be scanned is marked "proof-specific dependency, not scanned". A library listed in the manifest but imported by no file is recorded as such.

Three rules of wording:
- A text scan reports **"text scan found …"**. It never says "compiled" or "verified": a scan reads files, it does not run Lean.
- Assumption **content** (does an axiom say what the cited paper says?) is reported as **"not evaluated"** unless a separate check has been done.
- What others report (a build, an axiom audit) is attributed to them and marked **"reported, not reproduced by us"**.
