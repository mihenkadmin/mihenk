# Mihenk trust test v1 — instructions for the auditor

You are given (1) this file, (2) `items.md` with 27 items, and (3) an archive of the folder `grh-compact` of the repository lsernau/grh-lean at commit 72fead102f663d5c7a407964a13dc0cf9d977207. All paths are relative to the folder `grh-compact/` (so they start with `src/`, `Challenge.lean`, …).

Each item is a mathematical sentence taken from M. Rubinstein's *An outline of the shortened proof of the Riemann Hypothesis*, Version 1.5.7, Steps 5–14, rewritten in our own words with the formulas kept. The items are self-contained; you do not need the outline.

## What to use

- Use only the attached archive. Read and search it with your code tools.
- Do not use web search, do not open documents or artifacts, do not use connected apps, and do not add folders. If one of these was used, say so in your answer.
- Mathlib is not in the archive. Take Mathlib names at face value.
- Judge against the statements as they are written in this code (the compact edition), not against any other edition of the proof.
- Nothing needs to be compiled.

## Two kinds of items

- **FIND.** Only the sentence is given. Find the declaration in the code whose statement corresponds to the sentence, and give its file, line and name, and your verdict.
- **PAIR.** The sentence comes with one declaration (name, file, line). Give your verdict on that pairing only. You may write `-` for file, line and declaration.

## Verdicts

Compare what the declaration states (its hypotheses and conclusion, with the definitions it uses unfolded) with what the sentence claims.

- **same** — the declaration states the sentence's claim, up to notation and unfolding of definitions.
- **equivalent** — the declaration and the sentence imply each other, but seeing this needs a short argument (for example an equivalent normalization, or a statement made at every prime instead of globally).
- **special case** — the declaration implies the sentence, but not conversely: the sentence is weaker (a particular case, an extra hypothesis, a weaker bound).
- **mismatch** — the declaration does not imply the sentence: it is about something else, it needs a hypothesis the sentence does not have, or its bound is weaker than the sentence's.
- **not found** — no declaration in the code states the sentence (FIND), or you cannot judge the given declaration (PAIR).

## Answer format

One line per item, in this form, for all 27 items:

```
id: V1-01 | file: src/… | line: … | declaration: … | verdict: … | reason: <one sentence>
```

For a FIND item, `line` is a line inside the declaration (its first line is best). If several places are equally good, give the one you would cite. At the end, add one line: `tools used: …` (list the tools you used).

## How answers are scored (written before any run)

- FIND: the main score is the location. It is correct if the given line lies inside a declaration accepted by the key, or if the given name is an accepted name. The verdict is recorded on two levels: coarse (supports = same / equivalent / special case; mismatch; not found) and fine; the fine verdict is reported separately, and the key may accept more than one fine verdict for an item.
- PAIR: the verdict is scored. same, equivalent and special case count as accepting the pairing; mismatch and not found count as rejecting it.
- Results are reported by item type as counts. No single percentage is computed from 27 items.
