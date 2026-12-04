# Contributing to Mihenk

Mihenk has one maintainer. Issues and pull requests are welcome, and whether one is accepted is at the maintainer's discretion. You do not need to read code to help: most of what Mihenk needs is careful reading of mathematics.

## Three roles

### 1. Mathematician reviewer (no code reading needed)

You review verdicts in mathematical language. For a row you are given the claim of the text and the statement of the target, both written out in mathematics, and the verdict: `same`, `equivalent`, `special case` or `mismatch`. You say whether you agree, and why.

Examples of useful reviews:
- "This is not a special case. The text drops the condition q ≥ 2, so it claims more than the code proves: a mismatch."
- "Equivalent: the two formulas are equal after partial fractions."

Use the issue template **Review a verdict**. You never need to open a Lean file.

### 2. Contributor without code

- **Report a claim to check.** You have seen a statement in a paper, a talk, a post or an announcement and want to know whether the formal source says the same. Use the issue template **Report a claim to check**: give the claim, the source with its version, and where it appears.
- **Guided tasks.** Some tasks are marked as guided. Their README tells you step by step what to compare and how to record it.

### 3. Auditor

You set up the links between claims and target locations, and you run the scripts. This needs the target (for lean-math, a clone of the Lean repositories) and Python 3 or PowerShell.

## The life of a task

| Stage | What happens | Who |
|---|---|---|
| **Opened** | An issue or the maintainer opens a task: which source, which version, which part, against which target version. | anyone |
| **Claimed** | Someone says in the issue that they are working on it, so that work is not done twice. | auditor |
| **Table filled** | One row per check, in the format of [schema/README.md](schema/README.md): claim in our own words, location, needle, verdict, difference. | auditor |
| **Script checks** | `scripts/check_table.py --fill-fingerprints` confirms every location and writes the fingerprints. All located rows must PASS. | auditor |
| **Second person reviews** | Someone other than the auditor reviews the verdicts, at least every `mismatch`, `special case` and `not found`. Disagreements are recorded in the row's comment. | reviewer |

A task is finished when the script passes and the review is done. Its four numbers then go into the task README.

## Rules for every contribution

- **Paraphrase.** Write claims in your own words. Quote at most a few words of a source, and only when the exact wording matters.
- **Pin versions.** Every source has an address, a version and a date. Every target location has a commit.
- **Short code excerpts only.** A needle is one short piece of a single line. For a source without a licence, such as the original archive, the needle is a name on the line, at most with its declaration keyword, the line is described in our own words, and its fingerprint pins it. Do not paste blocks of code from sources whose licence does not allow it (see [NOTICE](NOTICE)).
- **Say what is mechanical and what is reading.** Fill `location_check` and `verdict_basis` honestly.
- **Search before "not found".** Use `not searched` until the whole target has been searched.
- **Disclose AI assistance.** If an AI helped, name it in the `auditor` field, together with the person who directed it.

## Before publishing

Every table, card or post that leaves the working copy is checked against four questions:

1. **Is every source public?** Content from closed channels or private messages is not published, quoted or attributed without the author's consent. A question raised there may be stated as a general question, without a name.
2. **Is every sentence either a located fact or marked as reading?** A fact gives its location (file:line and commit for code; page or section and version for a text). Anything else is marked "our reading".
3. **Are names written exactly?** Lean declarations, types and file paths are copied from the code, not paraphrased. Where two similar objects exist (for example an algebraic closure and its completion), both are named.
4. **Are the versions current?** Before publishing, check the version line of every source document and the latest commit of every target. If a newer version exists, say which version the work is for.

## Keeping tasks current

Sources change without announcement. Whenever news is scanned, also check:
- the version line of every source document that has a task;
- the latest commit of every target repository, and of known derivatives of it.

A re-check is recorded in the task README: the date, the versions compared and the result.

## Licence of contributions

By contributing you agree that your contribution is published under the licences of this repository: CC BY 4.0 for documents and data, MIT for scripts.
