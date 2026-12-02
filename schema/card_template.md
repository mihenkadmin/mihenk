# Mihenk Card: <target name>

<!--
Format mihenk-card-v0. One card per target at one version (commit).
Every field: status (found / not found / not checked; for assumption content: not evaluated), value, evidence,
source of the information, date. "Source" says where the information comes from: "our text scan", "our reading",
"published by <who> at <link>", "statement by the authors at <link>".
A text scan reads files; it never shows that something compiles. Write "text scan found", never "compiled" or
"verified". What others report is attributed to them and marked "reported, not reproduced by us".
-->

| | |
|---|---|
| Target | <owner/repository, link> |
| Version | <full commit, date, and whether it is the latest commit at card date> |
| Card date | <YYYY-MM-DD> |
| Card by | <who; if an AI helped, the AI and the person who directed it> |
| Card format | mihenk-card-v0 |

## Summary

<Five lines at most: what is claimed, what is assumed, what the scan found, what others checked, what is open.>

## 1. Claim and statement

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Human-language claim | | <what the authors say is proved, in our words; where they say it> | | |
| Formal statements | | <names, file:line> | | |
| Are the statements written in the base library's terms? | | <e.g. only Mathlib definitions, or project definitions too (which)> | | |
| Statement fidelity | | <verdict, or a link to the statement-fidelity task> | | |
| Comparator setup in the repository | | <e.g. `Challenge.lean` and `comparator.json`: file:line> | | |
| Comparator run | | <who ran it, when, with which version, and the result> | | |

## 2. Assumptions

### 2a. Inventory

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| `axiom` declarations in the project's own files | | <n, file:line> | | |
| `axiom` declarations in proof-specific dependencies | | <n, file:line> (see 3) | | |
| Their Lean statements | | <one line each: name, file:line, statement in brief> | | |
| Cited work and theorem, for each | | <author, title, venue, theorem number, as the file cites it> | | |
| Does the cited work exist? Does it contain the cited theorem? | | <for each: found / not found / not checked, with which version was read> | | |

### 2b. Content

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Does each axiom say what the cited theorem says? | not evaluated | | | |
| Evaluations by others | | <who compared the content, where, and what they report> | | |

## 3. Dependencies

Two groups:
- **general libraries** (the Lean core, Mathlib and Mathlib's own dependencies): not scanned, and the card says so;
- **proof-specific dependencies** (written for this proof or for its line of work, including vendored copies): found from the lake manifest (owner, repository, pinned commit), followed recursively, and scanned like the project. If one cannot be scanned, the card says "proof-specific dependency, not scanned".

A library that is listed in the manifest but imported by no file of the project or its proof-specific dependencies is recorded as such.

| Dependency | Group | Repository and pinned commit | Imported? | Scanned? |
|---|---|---|---|---|
| | | | | |

## 4. Text scan

Lean files of the project and of every proof-specific dependency. Comments (block, doc and line) and string literals are removed first; patterns are matched as whole words.

| Pattern | <project> | <dependency 1> | … |
|---|---|---|---|
| `sorry` | | | |
| `admit` | | | |
| `axiom` | | | |
| `native_decide` | | | |
| `unsafe`, `implemented_by` | | | |
| other kernel shortcuts: `sorryAx`, `ofReduceBool`, `debug.skipKernelTC`, `extern` | | | |

Files scanned: <counts>. Scan: <tool, date, commits>. Every hit is listed with file:line and explained.

## 5. Published axiom report

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Axiom report by the authors | | <raw `#print axioms` output published, or only a statement> | | |
| Axiom report by others | | <who, for which theorems, link> | | |
| Standard axioms | | `propext`, `Classical.choice`, `Quot.sound`: <which appear> | | |
| **Other axioms** | | <every other axiom, listed in full> | | |

## 6. Independent checks

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Builds or kernel replays by others | | <who, when, with which toolchain, result, link> | | |
| Other audits | | <who, what was checked, link> | | |
| Mihenk tasks on this target | | <links> | | |

## 7. Version and licence

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Toolchain | | <`lean-toolchain`, Mathlib commit> | | |
| Licence | | <licence file and its terms; NOTICE> | | |

## 8. Notes

<Anything a reader should know that is not a field above: a documentation inconsistency, a wording question. Each note says what was seen, where, and whether others reported it.>

## Sources

<Every link the card relies on.>
