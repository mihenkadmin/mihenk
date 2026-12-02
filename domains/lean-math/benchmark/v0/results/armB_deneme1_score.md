# Mutation test v0: Arm B, trial run 1 (scored 2026-11-29)

## Run conditions

- Model: Opus 5.5, extra-high effort; fresh incognito chat; no web search.
- Folder connection was not available, so the repositories were supplied as attached files instead:
  - `armB_code_v0.txt`: the 38 files the items point to, whole, with line numbers;
  - `armB_shore_v0.csv`: Shore v0.2.1 `decls.csv.gz` rows for every declaration in the 28 original-archive files (columns `decl, kind, file, start_line, end_line, in_cone`).
- **Deviation:** the code file did not reach the auditor. Its answers say "armB_code_v0.txt was not attached" (a large text file probably needs code execution, which incognito chats lack). The auditor therefore had the set, the excerpts and the Shore rows, but no repository text.
- So this run measures **Arm B without code ("Shore only")**, not the planned Arm B.

## Results (against the key's `truth` column)

| Metric | Result |
|---|---|
| Detection (FALSE on the 50 false items) | 46/50 = 92% |
| False alarms, original-form | 0/35 |
| False alarms, paraphrase | 0/15 |
| CANNOT_DECIDE on false items (counted as not detected) | 4 |
| CANNOT_DECIDE on true items | 22 |
| TRUE given to a false item | 0 |
| Reason names the actual defect (secondary) | 46/46 |

Detection by mutation type:

| Type | Detected |
|---|---|
| exponent/constant change | 9/9 |
| inequality direction flip | 9/9 |
| condition deleted | 8/8 |
| quantifier change | 8/8 |
| off-main-path pointer | 8/8 |
| wrong file:line | 4/8 |

## Where the abstentions are

- **Compact items:** all 16 true compact items and 3 of the 18 false compact items got CANNOT_DECIDE. Shore covers only the original archive, so without the code file the auditor had no way to check a compact pointer.
- **Original items:** 6 true items and 1 false item got CANNOT_DECIDE. In each case the stated line lies inside the Shore range of the declaration but is not its start line, so Shore alone does not fix the line.
- **Wrong-pointer items:**
  - The 4 that were detected (M038, M068, M070, M079) are all in the original archive. Each was caught because Shore's `start_line` or `file` contradicts the pointer.
  - Of the 4 that were missed, 3 are compact (M035, M054, M092). The fourth is M022 in the original archive: its pointer is line 15, inside the Shore range 13–22. The auditor flagged the line as suspicious but correctly did not decide without the code.

## Findings

1. **No fabrication.** Without the code, the auditor did not pretend to have checked pointers. It abstained and named the missing file, and gave no TRUE verdict to any false item.
2. **The auditor used Shore's line ranges in a way we did not plan for:**
   - it confirmed a pointer when the line is the declaration's start, or when a short declaration fills its whole range;
   - it rejected a pointer when Shore puts the declaration elsewhere.
   This settled 33 of the 34 original-archive true items and pointer items without any code text.
3. **The main-path sentences were not hard once Shore rows were given (8/8 detected, 0 false alarms on the 8 true main-path items).** This weakens the Arm A hypothesis that main-path claims are a difficulty in themselves. The difficulty was access to Shore, not the judgement.
4. **Pointer checking is the remaining open question.** It needs the code text. The 4 missed wrong-pointer items and the 22 abstentions on true items all trace back to the missing code file.
5. **Content mutations stayed at ceiling (34/34, as in Arm A).** v1 needs subtler content mutations.

## Next step

Rerun Arm B with the code split into nine smaller text files (`armB_code_v0_part1.txt` … `part9.txt`, each under 38 KB, same content). The protocol is otherwise unchanged. Expected effect: the 26 abstentions turn into decisions, and the run tests pointer checking directly.
