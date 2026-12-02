# Mihenk Card: <target name>

<!--
Template, format mihenk-card-v0 (draft). One card per target at one version.
Every field: status (found / not found / not checked), value, evidence, source of the information, date.
"source" says where the information comes from: "our text scan", "published by <who> at <link>", "statement by the authors at <link>".
A text scan reads files; it never shows that something compiles. Write "text scan found", never "compiled" or "verified".
-->

| | |
|---|---|
| Target | <repository, folder> |
| Version | <commit or release> |
| Card date | <YYYY-MM-DD> |
| Card by | <who; if an AI helped, the AI and the person who directed it> |
| Card format | mihenk-card-v0 (draft) |

## 1. Claim and statement

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Human-language claim | | <what the authors say is proved, in our words; where they say it> | | |
| Formal statement | | <name, file:line> | | |
| Statement fidelity | | <verdict, or a link to the statement-fidelity task> | | |
| Comparator setup in the repository | | <e.g. `Challenge.lean` and `comparator.json`: file:line> | | |
| Comparator run | | <who ran it, when, with which version, and the result> | | |

## 2. Assumptions

### 2a. Inventory

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Number of `axiom` declarations in the project's own files | | <n> | | |
| Their Lean statements | | <one line each: name, file:line> | | |
| Cited paper and theorem, for each | | <author, title, theorem number, as the file cites it> | | |
| Does the cited theorem exist in the cited paper? | | <for each: yes / no / not checked> | | |

### 2b. Content

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Does each axiom say what the cited theorem says? | not evaluated | | | |
| Evaluations by others | | <who compared the content, where, and what they found> | | |

## 3. Text scan of the project's own files

Comments are excluded. Dependencies (e.g. Mathlib) are not scanned. The `axiom` lines are the raw material of 2a.

| Pattern | Status | Count | Locations (file:line) |
|---|---|---|---|
| `sorry` | | | |
| `admit` | | | |
| `axiom` | | | |
| `native_decide` | | | |
| `unsafe`, `implemented_by` | | | |

Scan: <script or command, date, version>.

## 4. Published axiom report

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Published `#print axioms` result | | <for which theorems; link> | | |
| Standard axioms | | `propext`, `Classical.choice`, `Quot.sound`: <which appear> | | |
| **Other axioms** | | <every other axiom, listed in full> | | |

## 5. Independent checks

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Builds or kernel replays by others | | <who, when, with which toolchain, link> | | |
| Other audits | | <who, what was checked, link> | | |
| Mihenk tasks on this target | | <links> | | |

## 6. Version and licence

| Field | Status | Value and evidence | Source | Date |
|---|---|---|---|---|
| Toolchain | | <e.g. `lean-toolchain`, Mathlib commit> | | |
| Licence | | <licence file and its terms> | | |
