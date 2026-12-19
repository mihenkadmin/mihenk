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
| `claim_text` | yes | The claim, **in our own words**. No long quotations. For mathematics the summary may use LaTeX. |
| `reader_statement` | reader mode | What the **target** states at this location, in the reader's notation (see below). Derived from the target, not from the source. |
| `target_work` | yes | The target, for example a repository and folder. |
| `target_version` | yes | Commit or release of the target. |
| `target_file` | if located | Path relative to the target's root, with `/`. |
| `target_line` | if located | Line number, starting at 1. |
| `target_name` | if any | Name of the declaration, function or test. |
| `needle` | if located | A short exact text that occurs on the target line (dataset rows: the record's key). |
| `fingerprint` | if located | Written by `check_table.py --fill-fingerprints` (METHOD.md §7). |
| `checked_claim` | if located | What the script verifies, in one sentence. |
| `verdict` | yes | A category of METHOD.md §3. |
| `reader_difference` | reader mode | How the source's claim and the target's statement differ, in the reader's notation, in our own words. Empty if they are the same. |
| `reader_basis` | reader mode | How `reader_statement` was obtained from the target: `definitional unfolding`, `theorem` (naming each theorem with its location) or `our reading`. Several can apply; the cell says which part rests on which. |
| `reader_unfolds` | reader mode | The definitions that were opened to write `reader_statement`, with their locations. |
| `comment` | no | Anything else: the reasoning, a reference, a review note. |
| `location_check` | yes | `mechanical (line)`, `mechanical (dataset)` or `none`. A row without a location has `none`. |
| `verdict_basis` | yes | `mechanical`, `reading`, `search` or `n/a`. |
| `auditor` | yes | Who checked. If an AI helped, the AI and the person who directed it. |
| `checked_on` | yes | Date of the check, YYYY-MM-DD. |
| `format` | yes | `mihenk-v0`. |

### Reader mode

The four `reader_*` columns are the data of a "reader mode": for each row, what the target states and how the source differs from it, written for a reader who does not read the target's language. They use the domain's notation (lean-math: LaTeX; software-docs: plain language). They are derived from the target (the code), not from the source: the source's claim is in `claim_text`.

**Change in v0.1.3.** Up to v0.1.2 the columns `reader_statement` and `reader_difference` were named `statement_math` and `difference_math`, and `statement_math` held the source's claim in LaTeX. From v0.1.3 the source's claim, summarized, is in `claim_text`, and `reader_statement` holds the target's statement. `reader_basis` and `reader_unfolds` are new. The one table in the old layout (task-004) was converted.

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

Legacy tables have no `reader_*` columns and no `target_name`. Task-001 has extra columns, described in its README. The scripts read both layouts. In legacy tables a `not found` row has `reading` in `verdict_basis`; there the search was recorded as a reading.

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

Not mapped: Triade's `level` and `automated`; Mihenk's `verdict`, the `reader_*` columns, `fingerprint`, `location_check`, `verdict_basis`. Both projects give script verdicts named PASS / FAIL / UNVERIFIED.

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
