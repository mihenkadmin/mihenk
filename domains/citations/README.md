# Domain: citations

**Provisional pilot.** One task so far.

A citing text says something about a cited statement ("by Theorem 1.1 of X, ..."). This domain asks whether the cited statement, at a fixed version, says that. The source of a row is the citing sentence; the target is the cited statement. Nothing here judges whether a cited statement is true, or whether a proof that uses it is correct.

| Folder | Content |
|---|---|
| [tasks/](tasks/) | One folder per task, each with `table.csv` and a README. |

## What is specific to citations

- **Version.** A row names the version of the cited text that was read. For a cross-citation inside one repository this is the commit at which the citing paper was read, even when the bibliography links to a moving branch. For arXiv it is the version the citation names; when it names none, the latest version at the date of the citing paper. The row also gives the latest version on the day of the check.
- **Numbering.** "Theorem 5.3" is a number in a typeset document. The number is located in the TeX source by counting, and confirmed against the PDF of the same version. A journal version may number differently; when the citation follows a preprint's numbering, the preprint is read.
- **Withdrawal.** The row says whether the arXiv abstract page marks the paper as withdrawn. Retraction databases are consulted only when the citation gives a DOI; otherwise the row says they were not checked.
- **Verdicts** are those of [METHOD.md](../../METHOD.md), with the direction rule read as follows: if the citing sentence attributes to the cited place more than it states, `mismatch`; if the cited statement is more general than what the citing sentence takes from it, `special case`. A pointer ("for a related construction, see ...") that attributes no statement is `note: citation`: the row then records only that the cited place exists and is on the topic named.
- **Targets are not in this repository.** Rows carry a file, a line, a short search text and a fingerprint; the cited texts keep their own licences and are fetched by the reader (see each task).

## Running the checker

```
python3 scripts/check_table.py --domain citations --quiet
python3 scripts/mihenk_measure.py --domain citations
```

`scripts/check_table.ps1` covers the lean-math domain only.
