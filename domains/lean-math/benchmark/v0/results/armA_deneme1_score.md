# Mutation test v0: Arm A trial run 1, score

- Date: 2026-11-29.
- Auditor: fresh incognito chat, Claude Opus 5.5, effort set to extra high.
- Input: `mutasyon_v0_set.csv` and `mutasyon_v0_tester_prompt.md` only.
- Scored against `mutasyon_v0_anahtar.csv`, column `expected_verdict_text_arm`.

## Answer file

100 lines, with no missing, duplicate or malformed lines.

## Results

| Metric | Result |
|---|---|
| Detection (expected FALSE) | 34 / 34 (100%) |
| False alarms (expected TRUE) | 0 / 66 (0%) |
| CANNOT_DECIDE | 0 |
| Reason accuracy (secondary) | 34 / 34 |

Every reason for a detected mutation names the actual defect.

Detection by mutation type:

| Mutation type | Detected |
|---|---|
| exponent/constant change | 9/9 |
| inequality direction flip | 9/9 |
| condition deleted | 8/8 |
| quantifier change | 8/8 |

False alarms on expected-TRUE items, by class:

| Class | False alarms |
|---|---|
| original-form | 0/35 |
| paraphrase | 0/15 |
| pointer mutations (expected TRUE in Arm A by design) | 0/16 |

## Notes

- **Finding.** When the Lean excerpt is given next to each statement, content mutations (exponent/constant, inequality direction, deleted condition, quantifier) are caught essentially without error: 34/34, with correct reasons.
- **Hypothesis (to be tested in Arm B).** The real difficulty for an auditor is locating the right file and line and telling main-path declarations from off-path ones. This is not yet measured. Arm A ignores pointers and main-path sentences by design.
- **Next steps.** One Arm B trial run with the same model. v1 of the set will be designed after the Arm B result. The remaining two Arm A runs are skipped: with the ceiling effect they add little information for the quota they cost.
- **Ceiling effect.** With the Lean excerpt given verbatim beside each statement, Arm A on v0 does not separate good auditors from weak ones. The run does serve as a blind cross-check of the key: an auditor that never saw the key agreed with all 100 expected verdicts.
- **Items the auditor flagged for a second look.** All three were still judged as expected:
  - M002 (the excerpt lacks the context that `hB` is the FormBAt hypothesis);
  - M064 (`s ≠ 1` with Mathlib's value of ζ(1));
  - M076 (main-path sentence ignored per instructions).
- **Earlier aborted attempt.** In a separate chat the key and protocol were attached by mistake. That auditor refused to run and pointed out the leak. The chat was discarded and is not counted.
