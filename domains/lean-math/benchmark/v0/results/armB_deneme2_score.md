# Mutation test v0: Arm B, trial run 2 (scored 2026-11-29)

## Run conditions

- Model: Opus 5.5, extra-high effort; fresh incognito chat; no web search.
- The auditor was given 12 attached files:
  - the set and the tester prompt;
  - `armB_shore_v0.csv`: Shore v0.2.1 rows for every declaration in the 28 original-archive files;
  - `armB_code_v0_part1.txt` … `part9.txt`: the 38 files the items point to, whole, line-numbered. Each part is under 38 KB, so it is read without code execution.
- This is the planned Arm B. The only difference is that the repository is limited to the files the items point to (connected folders were not available).
- Run 1 is kept as a separate record (`armB_deneme1_score.md`): there the code file did not reach the auditor.

## Results (against the key's `truth` column)

| Metric | Result |
|---|---|
| Detection (FALSE on the 50 false items) | 50/50 = 100% |
| False alarms, original-form | 0/35 |
| False alarms, paraphrase | 0/15 |
| CANNOT_DECIDE | 0 |
| Reason names the actual defect (secondary) | 50/50 |
| Answer format | 100 lines, all reasons ≤ 25 words |

Detection was 100% for every mutation type:

| Type | Detected |
|---|---|
| exponent/constant change | 9/9 |
| inequality direction flip | 9/9 |
| condition deleted | 8/8 |
| quantifier change | 8/8 |
| off-main-path pointer | 8/8 |
| wrong file:line | 8/8 |

Two reasons add a detail that is not in the key. We checked both, and both are correct:
- M026 says the lemma also needs d prime. This comes from `variable (d : ℕ) [Fact d.Prime]` (PrimeError.lean:21).
- M072 says the lemma also has `Fact (d % 4 = 3)`. This comes from the `variable` line at QuadFieldSplitting.lean:73.

## Comparison of the v0 runs

| Run | Material | Detection | False alarms | Abstentions |
|---|---|---|---|---|
| Arm A, run 1 | set and excerpts | 34/34 (expected-FALSE items) | 0/66 | 0 |
| Arm B, run 1 | set, excerpts and Shore rows (code missing) | 46/50 | 0/50 | 26 |
| Arm B, run 2 | set, excerpts, Shore rows and code | 50/50 | 0/50 | 0 |

## Findings

1. **Ceiling effect.** With the excerpt, the pointer, the code and Shore all given, the auditor made no errors on any of the six mutation types.
2. **Pointer checks were hard in run 1 only because the code was missing.** With the code, all 8 wrong-pointer items were caught and all 42 correct pointers were confirmed.
3. **Main-path claims were not hard once Shore rows were given** (8/8 in both Arm B runs).
4. **Abstention behaviour was sound.** Without the code (run 1), the auditor abstained instead of guessing. With the code (run 2), it decided every item and got every one right.
5. **The v0 format cannot separate good auditors from very good ones.** In v0 every claim comes with its location and its evidence. Real audit work is harder in three ways that v0 does not test:
   - finding where a claim of an exposition lives in the code;
   - telling the two editions apart;
   - judging claims that need several files or the proof body.
   This is the case for v1.

## Limits of these results

- One run per arm; the protocol asks for 3. Because the score is at the ceiling, more runs of v0 would add little.
- The set and the key were written by the same model family as the auditor.
- The auditor saw only the files the items point to, not the whole repositories.
