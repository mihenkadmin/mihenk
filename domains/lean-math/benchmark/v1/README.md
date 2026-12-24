# Mihenk trust test v1 (open measure)

v1 asks one question: given a mathematical sentence that names no Lean declaration, can an auditor (a person or an AI system) find the corresponding declaration in the compact edition of Alpöge's Lean proof and give the right verdict? The answer key was fixed before any run; only its SHA-256 fingerprint is published now. Dry runs used a separate made-up item. The key opens on the date below.

This is an open measure, not a competition: there are no prizes and no ranking. Results are placed side by side.

## Files

| File | Content |
|---|---|
| `items.md` | the 27 items (16 FIND, 11 PAIR) |
| `instructions.md` | the instructions given to every auditor, including the verdict definitions, the answer format and the scoring rules |
| `score.py` | the scoring script; it reads the key and an answer file. It was corrected twice after the release; see "Changes after release" below. |
| `manifest_grh-compact_72fead10.txt` | the git blob hash of every file of the target folder |
| `KEY_SHA256` | the SHA-256 of `key.json`, which is published on the opening date. The last field of `key.json` is a random 256-bit number (a nonce), so the fingerprint cannot be guessed. The items were put in random order; the seed and the original order are in `key.json` and open with it. |

## Source and target

- Source: M. Rubinstein, *An outline of the shortened proof of the Riemann Hypothesis*, Version 1.5.7, 29 November 2026, Steps 5–14. (The file itself says Version 1.5.7; on 5 December 2026 the link text on the author's web page still said "version 1.5, 27 November 2026". The fingerprints below fix the file.) `rh-outline.tex` SHA-256 `6579266bc0626e2f9335274e5ca7630673100618ac49e16e1936f16025ecdb18`; `rh-outline.pdf` SHA-256 `b12aadc904568f7d8c15f68b5b9d1d4a944c411eb4cd947cf031b2088802ca14`.
- Target: lsernau/grh-lean, commit `72fead102f663d5c7a407964a13dc0cf9d977207`, folder `grh-compact`. The folder has 807 files; 796 of them are `.lean` files, and 794 of these are under `src/` (the other two are `Challenge.lean` and `scripts/PrintAxioms.lean`). "794 Lean files" elsewhere in Mihenk means the files under `src/`. The manifest lists `<git blob hash> <path relative to grh-compact/>`, sorted by path; its SHA-256 is `f458f9bde9a093f63d8d658e9dced4b24ac712020dbaeb1fb7492d1ea0b1496b`. To check a copy: `git ls-tree -r 72fead10 -- grh-compact` shows the same hashes.
- Item sentences are in our own words, with the formulas of the outline kept; each item gives its place in the outline.

## Dates

All dates are UTC calendar days. The answer key is published on 15 January 2027 (UTC); disputes are accepted until the end of 14 February 2027 (UTC).

**The opening date has changed.** On 5 December 2026 we announced that the key would open on 15 February 2027, with disputes until 1 March 2027. The key now opens one month earlier, on 15 January 2027, and disputes are accepted for 30 days instead of 14.

- Why: the runs we had planned ended on 5 December 2026 (see "Our runs"). While the key is closed, our results cannot be published, and audits that touch the same part of the code have to wait.
- What stays the same: the items, the instructions, the key and its SHA-256. When `key.json` is published, anyone can check it against `KEY_SHA256`, published on 5 December 2026.
- On the opening day we also publish the answer files and transcripts of our two runs, as stated under "Our runs".
- If you are running the test: publish the SHA-256 of your answer file before 15 January 2027 (UTC), not 15 February. We know of no outside participant, but a digest published elsewhere may have escaped us; if you published one, please open an issue with a link to it.
- After the key opens, this set can no longer be used blind. A second set is planned to take its place. For later sets, the key is planned to stay closed for 30 days.

This notice was prepared with AI assistance.

- Key fingerprint published: with this release (the release date is set by GitHub).
- Key opens: **15 January 2027** (first announced: 15 February 2027).
- Disputes: for 30 days after the key opens, until 14 February 2027 (first announced: 14 days, until 1 March 2027), through the repository's "review a verdict" issue template. Corrected scores are added in a separate column; first scores are not deleted. Every change to the key after it opens is recorded.

## Taking part

Run the test with your own auditor, using `instructions.md`, `items.md` and the target folder. Before the opening date, publish only the SHA-256 of your answer file somewhere dated (for example an issue in this repository); you may first add a random line at the end of the file. Keep the file unchanged and publish it after the key opens: a good answer file is close to the key, so it must not be seen before then. Participants work independently; this is not a joint project. After the key opens, every answer file whose SHA-256 was published before the opening date is scored with `score.py`, and the results are placed side by side.

## Our runs

We run Claude, ChatGPT and Gemini ourselves, so the table is not empty if nobody else takes part. A tool that cannot take the test is listed as "could not run", with the reason. A run that stops early (for example at a usage limit) is scored on the answers it gave, and the missing items are listed. If the interface switches the model during a run (free accounts can do this), the run counts as stopped at that point: the answers given before the switch are scored and the switch is recorded. A run that stopped early is not continued in a new chat. Each run is a fresh chat with memory and past-chat search off and no folder connected; the code is given as an archive; the date, the model name shown in the interface and the settings are recorded, and the full transcript is kept.

- Our official Claude run: model **Fable 5.2**, level **Orta** (medium), as shown in the claude.ai interface (Turkish), the same setting as in the dry run.
- Run 1, Claude (Fable 5.2, Orta), 5 December 2026: SHA-256 of the answer file `b2a37aecf0318475a33503c76ca5e100445dd04a6ae4407835d21deb69fe89b6`. The file and the transcript are published when the key opens.
- Run 2, ChatGPT (free account, temporary chat), 5 December 2026: SHA-256 of the answer file `34cd1d94fe382b40616a8f963727ad636769bb2fa1d7281a15aa02f55aeb1c6c`. We did not note a model name during the run, and the saved chat shows none (checked in its "…" menu); the personalization choice of the temporary chat was not recorded at run time. No model-switch notice was seen during the run. The file and the transcript are published when the key opens.
- Gemini, 5 December 2026: could not run. In the free Gemini web app we found no code environment and no way to give it the code folder; in two dry runs it saw the archive only as truncated raw text. No official run was started.
- Web search: in the claude.ai interface used for the dry run (5 December 2026) web search could not be switched off. The instructions forbid it, and every transcript is checked for the tools that were called. The report states, for each tool we run, whether web search could be switched off, and how many runs used a forbidden tool (web search, documents, connected apps, added folders) and were therefore repeated.

## Limits

- The key was written by Claude and checked by a second Claude chat. The test measures agreement with this key, not the judgment of an expert.
- 27 items, one text, one code base.
- The results table gives, for each tool, the account type (paid or free) and the model name shown in the interface. Our Claude run uses a paid account and our ChatGPT run a free one (Gemini could not run); free accounts can get a different model and lower limits, so the side-by-side results are not a comparison under equal conditions.
- The outline was written by Rubinstein with Claude, Codex and Gemini (according to the outline's web page).
- The outline is dated 29 November 2026. For a model whose training data ends before that date the items are new text; this cannot be assumed for later models, so each run records the model name and the date.

## Changes after release

The release v0.1.5 (5 December 2026, 17:14 UTC, commit `b24a7d7`) fixed the key fingerprint, the items, the instructions and the manifest. None of these has changed since. Later changes (dates and times in UTC):

| Commit | What changed | Why | Effect on scores |
|---|---|---|---|
| `991fcbe` (5 Dec 2026, 17:46) | `score.py`: verdict text is normalized; a blank or unknown verdict counts as invalid (before: as a rejection in PAIR items); list markers before `id:` are accepted; names are compared by dotted suffix (before: by the last component only). "Taking part": before the key opens, participants publish only the SHA-256 of their answer file (before: the answers themselves). The SHA-256 of run 1 was added. | A review of the released script found that formatted or blank verdicts were scored wrongly and that names were matched too loosely. Published answers would show the key to other participants. | None on run 1: the released script and the corrected one give the same scores. The corrected script was written while run 1 was in progress, before its answers arrived, and uploaded after. |
| `d96fd00` (5 Dec 2026, 18:06) | `score.py`, second correction: other dash characters are read as `-`, item ids are read in upper case, and `-` and `_` inside a verdict count as spaces. The root README's sentence on taking part was brought in line with the rule above. | A review found that ids written as `V1‑08` (with a non-breaking hyphen) or `v1-09` were counted as missing, and `special-case` as invalid. | None: on runs 1 and 2 all three versions of the script give the same scores. Made before run 2. |
| `d3ab9c0` (5 Dec 2026, 18:34) | Wording fixes outside this folder (root README, v0 README, licence page). | Out-of-date sentences. | None. |
| `bd6b5b4` (5 Dec 2026, 19:16) | The SHA-256 of run 2; Gemini listed as "could not run"; this table. | Record of our runs. | None. |
| `abe4155` (5 Dec 2026, 19:28) | Run 2: the sentence on the model name now says only what was checked (no name noted during the run; none in the saved chat). | Review by our second chat: the earlier sentence said more than was known. | None. |
| `3db3e61` (6 Dec 2026, 19:30) | task-001, task-002 and task-003: a paragraph saying, by the `edition` column, which folder each row's path is relative to; in task-003, note A4.3 gives both the outline's path and the file's path in the table's form. | The three pages did not say it (task-004 to task-006 name the folder). | None. |
| `b1a2b38` (6 Dec 2026, 22:48) | task-007 added (provisional); root README, tasks/README and NOTICE updated. | New task. | None. |
| `613fde8` (9 Dec 2026, 19:13) | task-008 added (provisional); tasks/README, root README, NOTICE and the checker's path list updated. | New task. | None. |
| `9f2dc0b` (11 Dec 2026, 16:27) | Blind reader pilot 001 added (`domains/lean-math/pilots/blind-reader-001/`); root README and NOTICE updated. task-005, rows S2-a and S2-c and the README's GRH item: reader_statement wording clarified at χ = 1, s = 1; verdict unchanged. | Record of a pilot. A reading of the task-005 sentence was ambiguous (found by the blind reader pilot). | None. |
| `b17d7e7` (12 Dec 2026, 01:34) | task-009 added (provisional); tasks/README, root README and NOTICE updated. | New task. | None. |
| `e8e8a98` (12 Dec 2026, 10:20) | task-010 added (provisional); tasks/README, root README and NOTICE updated. | New task. | None. |
| `2e6077b` (12 Dec 2026, 12:09) | task-011 added (provisional); tasks/README, root README and NOTICE updated. task-002 and task-003: re-check notes against the revised sources (no row affected). | New task; sources revised on 9 and 11 December 2026. | None. |
| `f8a0067` (12 Dec 2026, 12:26) | Corrections: task-007 P3, task-010 CS2, PC2 (verdicts), CS4 (wording); found by the blind pass of task-011. Root README, tasks/README and the task-011 README updated to match. | Corrections after release. | None. |
| `75dfa27` (12 Dec 2026, 19:52) | task-012 added (provisional); tasks/README, root README, NOTICE and the checkers' path lists (Python and PowerShell) updated. | New task. | None. |
| `360aed3` (12 Dec 2026, 20:21) | task-013 added (provisional); tasks/README, root README and NOTICE updated. task-008 table.csv: line endings changed from CRLF to LF, content unchanged. | New task; the same line endings as the other tables. | None. |
| `e982bf8` (12 Dec 2026, 20:58) | task-014 added (provisional); tasks/README, root README and NOTICE updated. task-013 (row CU1, README "Why this task" and "Context") and task-012 (row ER4): context notes, no verdict changed. | New task; the catalogue summarizes the manuscripts, which the earlier rows did not say. | None. |
| `eb38518` (13 Dec 2026, 07:00) | task-015 added (provisional); tasks/README, root README and NOTICE updated. | New task. | None. |
| `0235057` (16 Dec 2026, 20:52) | task-016 added (provisional), pinned to openai/math `d8a83e95` (14 Dec 2026); tasks/README, root README, NOTICE, README clone instructions and the checkers' path lists (Python and PowerShell) updated. task-013: re-check note against `d8a83e95` (README); no row affected. | New task; the update of 14 December 2026 moved ten line numbers of task-013 by one in the new version, and the rows stay pinned to `0a7d702b`. | None. |
| `0f976e1` (16 Dec 2026, 21:29) | task-016: README context notes (an outside report; comparison with Formal Conjectures) and one sentence on the outside report in the root README; no row affected. | Context for the rows; no verdict changed. | None. |
| `0cc09e2` (19 Dec 2026, 16:21) | Schema: `search` added to the values of `verdict_basis` (METHOD.md §6, schema/README.md). Tasks 013–016: `location_check` set to `none` in the 15 rows without a location. task-016 README: line range of the equal-exponent sentence (127–128), wording of rows BL3 and FL2 in the result table. | The tables of tasks 013–016 already used `search` and left these cells empty; the schema described neither. README wording brought in line with the table. | None. |
| `9e85c31` (19 Dec 2026, 16:43) | Checker (check_table.py, check_table.ps1): a run in which a located row could not be checked because its target is not available now ends with exit code 3 and prints a NO VERDICT line; a located row with no line number, with neither fingerprint nor needle, or a dataset row whose `checked_claim` names no value is now FAIL. METHOD.md §7 and README.md describe the exit codes. | A run that checked nothing ended with exit code 0. | None. |
| `f13fa9e` (19 Dec 2026, 17:29) | README.md and schema/README.md: the mapping of Mihenk's columns onto another project's table format removed ("Data format", schema/README.md), with that project's Related work entry; the Related work entry for ProofVMM removed; the ProofPatch entry marked as a preprint. The note in "Contributions to other projects" and the attributions in task-002 and domains/lean-math/README.md are kept. | The Mihenk format is its own design; the mapping described an early layout. Related work keeps established work and the closest prior method. | None. |
| `04d5903` (19 Dec 2026, 18:15) | A second domain as a provisional pilot: domains/citations/ with its first task, cite-001 (34 citations in four papers of `openai/math`), and its checker plugin scripts/plugins/citations.py. scripts/check_table.py reads a target file that is not valid UTF-8 as Latin-1 (two arXiv sources of cite-001 are Latin-1); results for the lean-math tables are unchanged. README.md: an entry for the pilot and two sentences on the commands. NOTICE: entry 10. | A new domain begins as a pilot; no item, rule or key of this test is touched. | None. |
| `8b1e59f` (20 Dec 2026, 15:22) | task-017 added (provisional), a development map, a new kind of task: METHOD.md §3 (Development maps); scripts/mihenk_measure.py reports development maps apart (its output for the other tasks is unchanged); the checkers' path lists (Python and PowerShell) gain the two compared repositories; tasks/README, root README and NOTICE updated. | A new kind of task; no item, rule or key of this test is touched. | None. |
| `156c57b` (20 Dec 2026, 21:28) | task-017 README (Scope) and root README (task-017 entry): the word "shorter" given as an attribution (the README of `alpoge-anon-claude`, line 37). This table: the label of task-017's row set to `8b1e59f`. | Wording and record-keeping. | None. |
| `8c122e7` (20 Dec 2026, 21:32) | task-018 added (provisional), statement fidelity for a written account (B. Liu, Hexagon `2612.04369v1`) against `alpoge-anon-claude` `d4095ec`; tasks/README, root README and NOTICE (entry 12) updated. | A new task of an existing kind; no item, rule or key of this test is touched. | None. |
| the commit that adds this row | Opening date of the key: 15 January 2027 (before: 15 February 2027). Disputes: 30 days, until 14 February 2027 (before: 14 days, until 1 March 2027). The date is updated in the root README, domains/lean-math/README.md and the READMEs of task-009 and task-010. This table: the label of task-018's row set to `8c122e7`. | Our planned runs have ended, and the closed key holds back our results and other audits; see "Dates". | None: the items, the instructions, the key and `score.py` are unchanged. |
