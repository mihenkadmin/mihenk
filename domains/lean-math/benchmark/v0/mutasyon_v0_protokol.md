# Mutation test v0: protocol and scoring (fixed before testing)

Fixed on 2026-11-29, before any test run. **Do not show this file or the key to an auditor.**

## Material

| File | Shown to auditor |
|---|---|
| `mutasyon_v0_set.csv` | yes |
| `mutasyon_v0_tester_prompt.md` | yes |
| `mutasyon_v0_anahtar.csv` (key) | no |
| `mutasyon_v0_protokol.md` (this file) | no |

All items refer to code at fixed commits:
- original: riemann-original, `40e56bab`;
- compact: lsernau/grh-lean (grh-compact), `72fead10`.

Main-path status is taken from Shore *rh-proof-dependencies* v0.2.1 (`decls.csv.gz`, column `in_cone`).

The set order was shuffled with seed 20261129.

## Composition (withheld from auditors)

**50 true items:**
- 35 original-form (worded close to the code);
- 15 paraphrases (re-expressed but still true; these measure false alarms).

**50 false items, by mutation type:**

| Mutation type | Count | Detectable in Arm A? |
|---|---|---|
| exponent/constant change | 9 | yes |
| inequality direction flip | 9 | yes |
| condition deleted | 8 | yes |
| quantifier change | 8 | yes |
| off-main-path pointer | 8 | no, needs Shore |
| wrong file:line | 8 | no, needs the repository |

Every mutation is false against the code. Each one was checked by reading the code at the stated commit; main-path claims were checked against Shore.

Eight true items carry a correct main-path sentence. Eight off-main-path mutations carry a false one.

## Expected verdicts

- **Arm B:** the key's `truth` column.
- **Arm A:** the key's `expected_verdict_text_arm` column. In Arm A the pointer and the main-path sentence are ignored by instruction, so the 16 pointer mutations are expected TRUE there.

Expected counts:

| Arm | Expected FALSE | Expected TRUE |
|---|---|---|
| A | 34 | 66 |
| B | 50 | 50 |

## Metrics (per arm, per run)

1. **Detection rate:** FALSE verdicts on items expected FALSE, divided by the number of such items.
2. **False-alarm rate:** FALSE verdicts on items expected TRUE, divided by the number of such items. Report it separately for original-form and paraphrase items.
3. **Abstention:** the number of CANNOT_DECIDE verdicts, split by expected verdict.
   - On an expected-FALSE item, CANNOT_DECIDE counts as not detected.
   - On an expected-TRUE item, CANNOT_DECIDE does not count as a false alarm.
4. **Detection rate by mutation type** (6 types).
5. **Reason accuracy (secondary):** for detected mutations, whether the reason names the actual defect (compare with the key's `explanation`). This is scored separately and does not change metrics 1–4.

Missing, duplicate or malformed answer lines count as CANNOT_DECIDE.

## Runs and blinding

- Each arm runs in at least 3 fresh chats with memory off (incognito), same model and same prompt. Report each run and the mean.
- A chat used for one run is not reused for another.
- Auditor chats receive only the set and the tester prompt.
- The key and this protocol are kept outside any folder that an auditor chat can reach.
- Arm B chats get read access to exactly three folders: the two repositories and the Shore folder. They must not have access to the folder that holds the key. They must also not see our own check tables (`rubinstein_checks.csv`, `outline_checks.csv`, `rosetta_pencere.csv`), which contain correct answers for many items. So connect the three folders one by one, never the whole project folder.

## Known limitations

- The items and the key were written by the same model family that may be tested. This can bias wording; a future version should include items written by people.
- Pointers follow the convention "the first line of `lean_text`". The wrong-pointer items use lines that clearly hold other code.
- Arm A cannot test pointer or main-path claims, by design.
