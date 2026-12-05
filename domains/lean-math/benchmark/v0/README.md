# Benchmark v0: a trust test for AI auditors

Can an AI auditor tell a true claim about Lean code from a subtly false one? Benchmark v0 is a blind test of that: 100 claims about the two Lean editions of the first case study, half of them true and half carrying a planted error. The protocol and the key were fixed before any test run (2026-11-29).

**The key is now public, so this set can no longer be used blind.** It is published as a record of what was tested and how. A harder set, trust test v1, was published on 5 December 2026: see [../v1/](../v1/).

## File names

The files keep the names they had during the test, which are Turkish: *mutasyon* = mutation, *anahtar* = key, *protokol* = protocol, *deneme* = trial (run).

| File | Content | Shown to the auditor |
|---|---|---|
| `mutasyon_v0_set.csv` | The 100 items: statement, edition, repository, commit, path, line, Lean excerpt | yes |
| `mutasyon_v0_tester_prompt.md` | Instructions for the auditor (Arm A and Arm B) | yes |
| `mutasyon_v0_anahtar.csv` | The key: truth, item class, mutation type, expected verdicts, explanation, true location | no |
| `mutasyon_v0_protokol.md` | Composition, metrics, blinding rules | no |
| `excerpt_sources.csv` | Where each original-archive excerpt comes from, with its SHA-256 (see below) | — |
| `results/` | The auditors' answers (`*.csv`) and our scoring of each run (`*_score.md`) | — |

The protocol names our check tables by their earlier file names: `rosetta_pencere.csv` is task-001, `rubinstein_checks.csv` is task-002, `outline_checks.csv` is task-003.

## Composition

- **50 true items:** 35 worded close to the code, 15 paraphrases (re-worded but still true; these measure false alarms).
- **50 false items**, six kinds of planted error: exponent or constant changed (9), inequality reversed (9), condition deleted (8), quantifier changed (8), a main-path sentence about an off-path declaration (8), a wrong file:line (8).

**Arm A** (text only) gives the auditor each statement with its Lean excerpt, and nothing else. Pointers and main-path sentences are ignored, so 34 items are expected false. **Arm B** also gives the code and Shore's main-path data, and judges the whole statement, so 50 items are expected false.

## Results

Auditor: Claude Opus 5.5, extra-high effort, a fresh incognito chat for each run, no web search.

| Run | Material given | Detection of false items | False alarms on true items | Abstentions |
|---|---|---|---|---|
| Arm A, run 1 | statements and excerpts | 34/34 | 0/66 | 0 |
| Arm B, run 1 | + Shore rows (the code file did not reach the auditor) | 46/50 | 0/50 | 26 |
| Arm B, run 2 | + Shore rows + code | **50/50** | **0/50** | 0 |

In every run, each detected error came with a reason that names the actual defect. Details: `results/*_score.md`.

## Findings

1. **v0 hit the ceiling.** With the code and Shore given, the auditor made no errors on any of the six kinds of planted error. v0 cannot separate good auditors from better ones.
2. **Checking is easy when the place is given.** Every item comes with its location and its excerpt. Comparing a claim with code that is put in front of you turned out to be easy.
3. **The real difficulty is finding the right place.** Real audit work starts from a sentence in an exposition and has to find where, in hundreds of thousands of lines, its counterpart lives, in which edition, and whether that is the declaration the main theorem uses. v0 does not test this.
4. **No fabrication.** When the code was missing (Arm B, run 1), the auditor abstained instead of guessing, named the missing file, and gave no TRUE verdict to any false item.
5. **Limits.** One run per arm, where the protocol asks for three; at the ceiling, more runs add little. The items and the key were written by the same model family as the auditor. The auditor saw only the files the items point to, not the whole repositories.

## Restoring the excerpts

The original archive has no licence file, so this repository does not reproduce multi-line excerpts of it. In `mutasyon_v0_set.csv`, `lean_text` is empty for the 66 original-archive items. `excerpt_sources.csv` records, for each of them, the path, the first line, the number of lines and the SHA-256 of the exact excerpt. The 34 compact-edition excerpts (Apache-2.0) are included.

To rebuild the set exactly as the auditors received it, from your own clone of the original archive at `40e56bab`:

```
python3 scripts/benchmark_v0_fill_excerpts.py --original ../riemann-original
```

It checks every excerpt's SHA-256 and the SHA-256 of the whole file, which must be:

```
c6bb4e82445c893b97c1aa51fa1b26b9c476d67cdf23b1ba210d2238c59e198e  mutasyon_v0_set_full.csv
```

The Arm B material (the code split into nine text files, and the Shore extract) can be rebuilt the same way with `scripts/benchmark_v0_armB_package.py`. That script prints the SHA-256 of each file it writes; the files used in run 2 had these:

| File | SHA-256 |
|---|---|
| `armB_code_v0_part1.txt` | `53f6e0985dc33df827226c423a9706bedfd8eda5788714ec24af073c707ff104` |
| `armB_code_v0_part2.txt` | `eba8ed7e449c4270d7d74075e222ba8a1aac1554ca5097721fdfefcca6c8037d` |
| `armB_code_v0_part3.txt` | `81a335e82ca4009a24ea9adad6b3353c0b7f3b9c57376120872057b2b486d193` |
| `armB_code_v0_part4.txt` | `3439f925a350a91498b5101fb7ce133654eafaddad65252635e19c748bb1f60c` |
| `armB_code_v0_part5.txt` | `0a924c992782f7c9f991efacb33811b915c1ff039431e367c0aca7584df9e2a4` |
| `armB_code_v0_part6.txt` | `a317d38602812f19e43742b752982cea68897d1217dbf77c3df201dd110577ee` |
| `armB_code_v0_part7.txt` | `b1f9892da1259d9143f8e484ef25d952c730af7aadc767e94a6f7e65532ef71f` |
| `armB_code_v0_part8.txt` | `1adea179a24c46f1c2a8077d6590c2fc013d3894c56c3328e60bd433486f8adc` |
| `armB_code_v0_part9.txt` | `db38ebbcce7879f09a0e5cbd63d0bfb9c8ca5c164652efb34c71ee0f0bd475eb` |
| `armB_shore_v0.csv` | `a47dc3f5f3011d22875b39a1492f2c973538634ddf80bf0cf8e6fc5fddad0441` |
