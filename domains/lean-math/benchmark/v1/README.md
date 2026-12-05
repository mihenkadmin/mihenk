# Mihenk trust test v1 (open measure)

v1 asks one question: given a mathematical sentence that names no Lean declaration, can an auditor (a person or an AI system) find the corresponding declaration in the compact edition of Alpöge's Lean proof and give the right verdict? The answer key was fixed before any run; only its SHA-256 fingerprint is published now. Dry runs used a separate made-up item. The key opens on the date below.

This is an open measure, not a competition: there are no prizes and no ranking. Results are placed side by side.

## Files

| File | Content |
|---|---|
| `items.md` | the 27 items (16 FIND, 11 PAIR) |
| `instructions.md` | the instructions given to every auditor, including the verdict definitions, the answer format and the scoring rules |
| `score.py` | the scoring script; it reads the key and an answer file. Corrected on 5 December 2026 while our first official run was in progress (the corrected script was written before that run's answers arrived and uploaded after; on that run the script of release v0.1.5 and the corrected script give the same scores): verdict text is normalized, an unknown verdict counts as invalid and earns no point, list markers before `id:` are accepted, and names are compared by dotted suffix (see the header of the script). Corrected a second time on 5 December 2026, before our second official run: other dash characters are read as `-`, item ids are read in upper case, and `-` and `_` inside a verdict count as spaces. On our first official run all three versions of the script give the same scores. The key and its fingerprint did not change. |
| `manifest_grh-compact_72fead10.txt` | the git blob hash of every file of the target folder |
| `KEY_SHA256` | the SHA-256 of `key.json`, which is published on the opening date. The last field of `key.json` is a random 256-bit number (a nonce), so the fingerprint cannot be guessed. The items were put in random order; the seed and the original order are in `key.json` and open with it. |

## Source and target

- Source: M. Rubinstein, *An outline of the shortened proof of the Riemann Hypothesis*, Version 1.5.7, 29 November 2026, Steps 5–14. (The file itself says Version 1.5.7; on 5 December 2026 the link text on the author's web page still said "version 1.5, 27 November 2026". The fingerprints below fix the file.) `rh-outline.tex` SHA-256 `6579266bc0626e2f9335274e5ca7630673100618ac49e16e1936f16025ecdb18`; `rh-outline.pdf` SHA-256 `b12aadc904568f7d8c15f68b5b9d1d4a944c411eb4cd947cf031b2088802ca14`.
- Target: lsernau/grh-lean, commit `72fead102f663d5c7a407964a13dc0cf9d977207`, folder `grh-compact`. The folder has 807 files; 796 of them are `.lean` files, and 794 of these are under `src/` (the other two are `Challenge.lean` and `scripts/PrintAxioms.lean`). "794 Lean files" elsewhere in Mihenk means the files under `src/`. The manifest lists `<git blob hash> <path relative to grh-compact/>`, sorted by path; its SHA-256 is `f458f9bde9a093f63d8d658e9dced4b24ac712020dbaeb1fb7492d1ea0b1496b`. To check a copy: `git ls-tree -r 72fead10 -- grh-compact` shows the same hashes.
- Item sentences are in our own words, with the formulas of the outline kept; each item gives its place in the outline.

## Dates

All dates are UTC calendar days. The answer key is published on 15 February 2027 (UTC); disputes are accepted until the end of 1 March 2027 (UTC).

- Key fingerprint published: with this release (the release date is set by GitHub).
- Key opens: **15 February 2027**.
- Disputes: for 14 days after the key opens (until 1 March 2027), through the repository's "review a verdict" issue template. Corrected scores are added in a separate column; first scores are not deleted. Every change to the key after it opens is recorded.

## Taking part

Run the test with your own auditor, using `instructions.md`, `items.md` and the target folder. Before the opening date, publish only the SHA-256 of your answer file somewhere dated (for example an issue in this repository); you may first add a random line at the end of the file. Keep the file unchanged and publish it after the key opens: a good answer file is close to the key, so it must not be seen before then. Participants work independently; this is not a joint project. After the key opens, every answer file whose SHA-256 was published before the opening date is scored with `score.py`, and the results are placed side by side.

## Our runs

We run Claude, ChatGPT and Gemini ourselves, so the table is not empty if nobody else takes part. A tool that cannot take the test is listed as "could not run", with the reason. A run that stops early (for example at a usage limit) is scored on the answers it gave, and the missing items are listed. If the interface switches the model during a run (free accounts can do this), the run counts as stopped at that point: the answers given before the switch are scored and the switch is recorded. A run that stopped early is not continued in a new chat. Each run is a fresh chat with memory and past-chat search off and no folder connected; the code is given as an archive; the date, the model name shown in the interface and the settings are recorded, and the full transcript is kept.

- Our official Claude run: model **Fable 5.2**, level **Orta** (medium), as shown in the claude.ai interface (Turkish), the same setting as in the dry run.
- Run 1, Claude (Fable 5.2, Orta), 5 December 2026: SHA-256 of the answer file `b2a37aecf0318475a33503c76ca5e100445dd04a6ae4407835d21deb69fe89b6`. The file and the transcript are published when the key opens.
- Web search: in the claude.ai interface used for the dry run (5 December 2026) web search could not be switched off. The instructions forbid it, and every transcript is checked for the tools that were called. The report states, for each tool we run, whether web search could be switched off, and how many runs used a forbidden tool (web search, documents, connected apps, added folders) and were therefore repeated.

## Limits

- The key was written by Claude and checked by a second Claude chat. The test measures agreement with this key, not the judgment of an expert.
- 27 items, one text, one code base.
- The results table gives, for each tool, the account type (paid or free) and the model name shown in the interface. Our Claude run uses a paid account and our ChatGPT run a free one (Gemini: as recorded); free accounts can get a different model and lower limits, so the side-by-side results are not a comparison under equal conditions.
- The outline was written by Rubinstein with Claude, Codex and Gemini (according to the outline's web page).
- The outline is dated 29 November 2026. For a model whose training data ends before that date the items are new text; this cannot be assumed for later models, so each run records the model name and the date.
