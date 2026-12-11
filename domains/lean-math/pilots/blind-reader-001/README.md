# Blind reader pilot 001

A small test of one step of the method: can a reader that has not seen our table put a Lean statement into plain language well enough that comparing the two shows our table's differences, without raising false alarms?

This is a pilot: five statements, one run, one translator. It is not a benchmark and gives no score for any model.

## What was done

1. **Criterion first.** Before any translation was asked for, the scoring criterion was written and fixed: [kriter.md](kriter.md) (SHA-256 `51b436dc4792a952babaa1f3de871f346f264d3b4f201c63954a190deaeff604`). It lists the 7 differences recorded in the task-005 table (D1–D7) and three questions (Q1–Q3).
2. **Translation by another model family.** The five main statements of the compact edition (`lsernau/grh-lean`, folder `grh-compact`, commit `72fead10`: `src/Main.lean` lines 4, 6, 8, 10, 12, with the four definitions of `src/Statements.lean`) were given to ChatGPT (OpenAI) in a temporary chat on 9 December 2026; the answer came back at about 20:00 UTC. The interface showed no model name. Web search cannot be switched off in a temporary chat; the prompt asked the model not to search, and the saved chat shows no sign of a search (no search notice, no source links).
   The prompt (SHA-256 `cd976f93ef8fb529b9b6d3632b477d2c90149049d666be806ef42c512712a68b`, 4,813 bytes) is not included here, because it contains Lean text (see [NOTICE](../../../../NOTICE), item 8). It was built as follows: the project's statement names were replaced by neutral names (S2–S5, T1–T5); below the statements came the Mathlib definitions of the names they use, one level deep, copied from Mathlib at commit `56a005855ea17e0b0958f73ec801ae140b0a1679` with Mathlib's own doc comments (`RiemannHypothesis`, `riemannZeta`, `hurwitzZetaEven`, `DirichletCharacter`, `FactorsThrough`, `changeLevel`, `conductorSet`, `conductor`, `IsPrimitive`, `MulChar`, `DirichletCharacter.LFunction`, `ZMod.LFunction`). The instruction, in our words, was: write each statement in plain mathematical language, state every condition and quantifier separately, say where you are unsure, do not search the web and use only the text given. The translator saw no table, no `reader_statement` and no commentary of ours.
   The answer is [ceviri_chatgpt.txt](ceviri_chatgpt.txt) (SHA-256 `28692a6c0e3a950e1d919c45ecca02c3d5f9df800fa50c888ba204983d3b4cce`). **It is AI-generated text (ChatGPT), unedited.**
3. **Blind comparison.** A fresh Claude agent, which had not seen this work, was given only [ciftler.md](ciftler.md) (SHA-256 `0ceb0e550f572fdf986789b23d6fbe7e1d86f6098f53ae8975a2b46db56625fc`): for each statement, our `reader_statement` as text A and the translation as text B, unlabelled. For statements 3–5, our `reader_statement` of task-005 row S2-c was split into its parts (a), (b), (c), with its shared definitions repeated; that is the only edit. Text A is the wording before the clarification made in this commit. The agent's own log is [ajan_kayit.txt](ajan_kayit.txt): it read that one file and wrote its log (2 tool calls, 32 s); it declares no other file and no web use.
4. **Scoring.** The criterion's questions were then answered against the Lean text and Mathlib.

File names are Turkish: *kriter* = criterion, *çeviri* = translation, *çiftler* = pairs, *ajan kaydı* = agent log.

## Result

**Q1. Differences of our table found by the blind reading.** Found 3, partly 2, not found 2.

| | Difference in the table | Blind reading |
|---|---|---|
| D1 | Mathlib's ζ has a finite value at s = 1, and the RH statements add s ≠ 1 | partly: s ≠ 1 is listed and s = 1 called an exceptional point, but ζ(1) is not said to be finite |
| D2 | s ≠ 1 excludes nothing | not found |
| D3 | the excluded points are the trivial zeros −2, −4, … | found |
| D4 | the GRH statements quantify over the strip 0 < Re s < 1, not over "nontrivial zeros" | partly: the strip is named, but not contrasted with nontrivial zeros |
| D5 | imprimitive characters are covered in the strip; half-plane form with the exception χ = 1, s = 1 | found |
| D6 | nothing is stated for Re s ≤ 0 | not found |
| D7 | statement 2 is the same proposition as statement 1 | found |

D2 and D6 are things the formal statement does not say. A faithful translation cannot show what is not there, so "not found" here means that the translation did not make the point visible, not that it is wrong (see Q3). This is where the `reader_difference` column adds something to a plain translation.

**Q2. Differences not in our table.**
- No substantive difference between the translation and our `reader_statement` in any of the five statements.
- One real point of wording in our table: our sentence for statement 3 said "L(s, χ) ≠ 0 for Re s > 1/2, unless χ = 1 and s = 1". The comparing agent noted that "unless" can be read as saying that L vanishes there, while the formal statement says nothing at that point. Raised by the comparing agent, not by the translator. It is a point of wording, not a difference in the statement. Clarified in this commit in task-005 (rows S2-a and S2-c, and the GRH item of the task README); the verdicts are unchanged.
- One false alarm, withdrawn by the comparing agent itself: it first said statement 4 fails for imprimitive characters, then corrected itself (their extra zeros lie on Re s = 0, outside the strip).
- One remark that is not a difference: the translator noted that the text given does not show that the infimum defining the conductor is attained. Mathlib proves it (`Mathlib/NumberTheory/DirichletCharacter/Basic.lean`, line 247, `conductor_mem_conductorSet`), and the translator itself said the formal condition is unambiguous.

**Q3. Errors in the translation.** None found: every condition and quantifier of the five statements is present and in the right direction. Checked against `src/Main.lean` and `src/Statements.lean`; the comparing agent agrees.

## Limits

- Five statements, one run, one translator.
- Q1 was scored by the same chat that wrote the criterion and knew D1–D7, so this step is not blind. The blind steps are the translation and the comparing agent's A–B comparison.
- The comparing agent may have guessed from the style which text came from us; blinding here only means that the source was not named.
- The comparing agent's tool log is its own declaration; its tool calls could not be inspected independently.
- That the criterion was fixed before the translation rests on our own record: its SHA-256 was not published or timestamped anywhere outside our files before the translation was made.
- The translation is another model family (ChatGPT); the comparison and the final classification are the same family as the auditor (Claude). Blinding addresses anchoring, not the shared-model-family problem.
- In task-005 all these rows are in the right class, so the pilot measures false alarms and whether the method is workable, not whether it catches errors.

## Files

| File | Content | SHA-256 |
|---|---|---|
| [kriter.md](kriter.md) | the criterion, fixed before the translation; unchanged (its note "private until both chats review the result" refers to that review, which has now been done) | `51b436dc…f604` |
| [ceviri_chatgpt.txt](ceviri_chatgpt.txt) | the translation; AI-generated (ChatGPT), unedited | `28692a6c…4cce` |
| [ciftler.md](ciftler.md) | the unlabelled pairs given to the comparing agent | `0ceb0e55…25fc` |
| [ajan_kayit.txt](ajan_kayit.txt) | the comparing agent's own log | `4b811a37…9d82` |
| `SHA256SUMS.txt` | full SHA-256 of the files above | |
| (not included) | the prompt | `cd976f93…a68b` |

Check with `sha256sum -c SHA256SUMS.txt` in this folder.
