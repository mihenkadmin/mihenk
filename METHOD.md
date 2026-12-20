# Mihenk measure v0

This file is the domain-independent core of the method. What is specific to one kind of source (for example Lean proofs and their main-path data) is in `domains/<domain>/README.md`.

## 1. Terms

| Term | Meaning |
|---|---|
| **source** | The human-language text being audited: a paper, an announcement, an outline, a forum post, documentation. Always cited with address, version and date. |
| **target** | The machine-checkable work the text talks about: a formal proof, a code base, a test suite. Always pinned to a version (a commit). |
| **claim** | One statement of the source, written again in our own words. |
| **location** | Where the claim's counterpart sits in the target: file, line, name. |
| **check row** | One claim linked to one location, with one verdict. This is the unit of counting. |
| **companion row** | A row that records data about another row's location rather than a check (in lean-math: the main-path value from Shore's dataset, id ending in `-shore`). |
| **needle** | A short exact text that must occur on the target line. |
| **fingerprint** | A hash of the target line, used to notice when the target moves or changes (§6). |

## 2. How a claim is checked

1. **State the claim** in our own words (`claim_text`), without long quotations. For mathematics the summary may use LaTeX; it is still a summary, not a copy.
2. **Find the location** in the target at a fixed version. Compare with what the target actually uses: in lean-math, the instance on the main path, not a general definition with the same name.
3. **Record the location**: file, line, name, needle and fingerprint.
4. **Compare** the claim with the target and choose a verdict (§3).
5. **Write the difference** in our own words (`reader_difference` and `comment`): extra or missing conditions, a different constant, a more general form.
6. **Run the checker.** It confirms the location mechanically.
7. **Review.** A second person reviews the verdict (see CONTRIBUTING.md).

**Reader mode.** Rows in format v0 can also say what the target states, for a reader who does not read the target's language. `reader_statement` gives the target's statement in the reader's notation (lean-math: LaTeX). It is derived from the target, not from the source. `reader_basis` says how it was derived: by opening definitions (`definitional unfolding`), with the help of named theorems (`theorem`, each with its location), or by an interpretation of ours (`our reading`). `reader_unfolds` lists the definitions that were opened. A location cited in these columns can be given its own `basis (not scored)` row, so that the checker confirms it too.

Two search rules:
- An empty search is not absence. Texts and code spell the same thing differently (in Lean, `3 / 2` with spaces).
- `not found` is used only after a real search of the whole target. Until then the row is `not searched`.

## 3. Categories

### Scored

These enter the four numbers (§5).

| Verdict | Meaning |
|---|---|
| `same` | The text states what the target states, up to notation. |
| `equivalent` | A different form of the same statement, for example an algebraically equal formula or an equivalent condition. The difference is written down. |
| `equivalent (inside another statement)` | The claim is one part of a larger statement of the target, for example one conjunct, or one case of a definition. |
| `special case` | The text's statement is a special case of the target's, so the target is more general. This is not an error. |
| `mismatch` | The text's statement is not what the target proves at that place: a stronger claim, a missing condition, a wrong constant, a reversed inequality. |
| `not found` | No counterpart in the target after a full search. |
| `not searched` | Not yet searched across the whole target. |

### Unscored

These are counted separately and never enter the four numbers.

| Category | Meaning |
|---|---|
| `different route (stated by the text)` | The text itself says that it proves this step differently from the target. The target's route is shown in the row. |
| `not expected in code` | Classical background facts, numerical examples, pure notation. Definitions are not in this group: they are checked like other statements. |
| `repeated in Part II (counted there)` | The same statement appears again later; it is counted once, where it is stated in full. |
| `compact counterpart (not scored)`, `not found in compact`, `not searched in compact`, `original counterpart (note)` | Rows about a second edition of the target, kept for reference. |
| `hub` | An anchor row in a map that links several sources to the same location. |
| `named, not stated` | The source names a statement (for example "the Riemann Hypothesis") but does not state it, so there is nothing to compare. The row shows where the target states it. A comparison with a standard formulation, if made, is a separate row with its own source. |
| `basis (not scored)` | A location cited in another row's `reader_basis` or `reader_unfolds`, kept as its own row so that the checker confirms it. Not a verdict. |

### Notes

Notes record things a reader should know that are not verdicts on a claim.

| Note | Meaning |
|---|---|
| `note: citation` | The text cites a place in the target that the main result does not use, or that is not the place it means. This is a note, not an error, because the claim itself may still hold. |
| `note: correction` | A small error in the text, such as a misprint, that does not change the claim. |
| `note: reading` | An interpretation of ours that the target does not state literally. |
| `note: adjacent step` | Material next to the checked step, mentioned for context. |
| `note: in code, not in text` | Something the target does that the text does not mention. |
| `note: deferred to …` | The text postpones the step to a later section. |

When a note is settled, it becomes `note closed: …`, with how it was settled: `text is right`, `citation` (the citation was explained), `confirmed in code (…)` with who confirmed it, `shown from code (deduction)`.

### Development maps

A development map compares two formal developments of the same result step by step. For a fixed selection of statements of one development (the source), each row gives the counterpart in the other (the target), if there is one, and how the two statements compare. A map says nothing about whether either proof is correct, and does not say whether the two are "the same proof". Both sides are formal statements, so the direction rule of `mismatch` and `special case` does not apply, and these two verdicts are not used. The labels:

| Label | Meaning |
|---|---|
| `same` | The two statements say the same thing about the same objects; names and bound variables may differ. |
| `equivalent` | The two say the same thing after a step written in the row (for example a definition opened one level); the row says whether the step is our reading. |
| `note: stronger in …` | One statement gives more than the other at this step (a hypothesis dropped, a conclusion widened); the label names the stronger development, and the row lists what it adds. |
| `note: same step, stated differently` | No statement of one development at this step matches a statement of the other; the row names the statement of the other development that plays the same part, or plays part of it (the row then says which part), and says how the two differ. |
| `note: only in one side (i)` | No counterpart after a search of the whole other development; the search is written in the row. |
| `note: only in one side (ii)` | No counterpart at the depth compared; one may exist deeper. The row says where it might be. |

If no statement of the other development plays that part, the row is `note: only in one side (i)` or `(ii)` instead.

None of these labels is scored: a development map has no coverage, fidelity or main-path share. `scripts/mihenk_measure.py` gives for it only the number of rows and the count of each label; it treats a task as a development map when the Type column of the domain's tasks/README.md says so.

## 4. Counting rules

- The unit is the **check row**. A claim that maps to several locations has sub-rows (`II.1-a`, `II.1-b`), each with its own verdict.
- **Statements** are counted by removing the sub-row suffix from the id. Reports give both numbers.
- Companion rows, unscored rows and notes are not check rows.
- A statement that appears twice is counted once (see `repeated …` above).

## 5. The four numbers

For one source (one exposition, at one version), against one target version:

- S = the number of scored check rows;
- L = located rows = `same` + `equivalent` + `equivalent (inside …)` + `special case` + `mismatch`.

| Number | Definition | What it says |
|---|---|---|
| **Coverage** | L / S | How much of what was checked could be located in the target. |
| **Fidelity** | (L − mismatches) / L | Of what was located, how much the target confirms. |
| **Mismatches** | the number of `mismatch` rows, also as a share of L | The errors, as a count. This is the headline number, and each one is listed. |
| **Main-path share** | Among located rows that have a main-path companion: the share on the main path | How much of what the text points to is actually used by the main result. A text can be faithful and still point to code the result does not use. |

Report rules:
- Always give the counts with the percentages, the number of check rows and statements, and the versions of the source and the target.
- If a domain has no main-path data for a target, the main-path share is "n/a".
- Coverage and fidelity are not a grade of the text. They describe the part that was checked, and the task's README says which part that was.

`scripts/mihenk_measure.py` computes the four numbers from a table. With `--by-prefix` it also gives them per source, for tables that mix several sources.

## 6. What is mechanical and what is reading

Each row says which of its parts a machine checked.

| Column | Values |
|---|---|
| `location_check` | `mechanical (line)`: the checker confirms the needle or fingerprint on the line. `mechanical (dataset)`: the checker confirms a value in the domain's dataset. `none`: no location. |
| `verdict_basis` | `mechanical`: the verdict follows from a checked value (for example a main-path flag). `reading`: someone compared the meaning. `search`: the claim was looked for and not found; the row's comment says where and how. `n/a`: no verdict. |

A `reading` verdict is a judgement, and it can be argued. The location it rests on is not a judgement.

## 7. Staleness and fingerprints

Targets change, and a check is only valid for the version it names. Every located row stores a fingerprint of its target line:

```
fingerprint = "sha256:" + first 16 hex digits of SHA-256( UTF-8 text of the target line, surrounding whitespace removed )
```

A dataset row stores the same kind of hash over a canonical text of its record, which the domain defines.

The checker compares the fingerprint with the target as it is now:

| Result | Meaning | What to do |
|---|---|---|
| `PASS` | The line still has the stored fingerprint. | Nothing. |
| `MOVED` | The same text is now on another line (printed). | Update the line number; the verdict stands. |
| `CHANGED` | The text is nowhere in the file any more. | Redo the check. |
| `FAIL` | No fingerprint, and the needle is not on the line; or a dataset record contradicts the table; or a located row (a row that names a target file) is incomplete: no line number, neither fingerprint nor needle, or a dataset row whose `checked_claim` names no value. | Fix the row. |
| `UNVERIFIED` | No location, or the target is not available. Never counted as FAIL. | No location: nothing. Target not available: supply the target; until then the run does not end with exit code 0. |

The source has a version too. When an exposition gets a new version, its existing table stays valid for the old version. The new version needs a re-check of the parts that changed.

## 8. Auditor reliability

An auditor, human or AI, is only as good as its measured record. A **benchmark** measures it:
- a set of claims about the target, with a key that is fixed before any test;
- half of the claims are true. Claims taken from real texts must be true, if necessary with a `special case` label. No true statement is labelled false;
- the other half are false: subtle corruptions that we made ourselves (a changed exponent, a flipped inequality, a deleted condition, a changed quantifier, a pointer off the main path, a wrong file:line);
- the auditor sees the claims and the instructions, never the key or the protocol;
- reported: the detection rate on false claims, the false-alarm rate on true claims, the number of abstentions, and whether the reasons name the real defect;
- a reported location counts as correct if it is within 3 lines of the key's location, or if the same statement really is at the reported place (for example where a definition is used rather than where it is made). This is confirmed from the target when scoring;
- once its key is published, a set cannot be used blind again.

See `domains/lean-math/benchmark/v0/` for the first such test and its results.

## 9. Limitations

- **One auditor.** In v0.1 every verdict was made by one AI auditor, directed and reviewed by one person. The second-person review of CONTRIBUTING.md has not happened yet for these tables.
- **Reading is judgement.** The category of a `reading` row can be disputed. The row says what was compared, so the dispute can be specific.
- **Coverage depends on scope.** The numbers describe the parts that were checked (for example Parts I–II of a long paper), not the whole text.
- **Fidelity is not correctness.** It says that the text agrees with the target. It says nothing about whether the target proves what was intended (that is statement fidelity) or whether the target is correct (that is the proof checker's job).
- **Single-line fingerprints.** A fingerprint covers one line. A change on a neighbouring line of a multi-line statement (for example a hypothesis on the next line) is not detected.
- **One main-path dataset.** In lean-math, the main-path share rests on one dataset (Shore v0.2.1), which covers the original archive only.
- **PDF text.** Formulas in PDF sources were read from extracted text, which garbles some of them. Rows that depend on such a formula say so.
- **Benchmark ceiling.** Benchmark v0 is too easy to separate good auditors from better ones.
- **Same model family.** The items and the key of benchmark v0 were written with Claude, the same model family as the auditor it tested. This can bias the wording in the auditor's favour. A future set should include items written by people. The same applies to any task whose source was itself written by Claude (task-006): there Claude checks Claude's text, and agreement may reflect shared habits rather than independent confirmation.
