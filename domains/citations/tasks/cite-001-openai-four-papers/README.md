# cite-001: 34 citations in four OpenAI papers, in two groups: 14 to other papers of the same repository, 20 to arXiv

**Type:** citation fidelity (a citing sentence against the cited statement). **Checked:** 2026-12-19 (UTC). **Auditor:** Claude (Anthropic), directed by Cengiz Yıldırım; a first blind pass was made by a separate Claude agent. **Layout:** format mihenk-v0, with the reader columns. **Status: provisional pilot.**

> **This task does not judge any proof or any cited result.** It asks only whether the cited place says what the citing sentence takes from it.
>
> **Provisional, not reviewed by a person.** The verdicts were reviewed only by other chats of the same auditor. A mathematician's review is needed before they are cited, above all for the rows whose basis is "our reading".
>
> **Same model family.** The blind pass and the final rows were both made by Claude. Agreement between them may reflect shared habits rather than independent confirmation.
>
> **Conflict of interest.** The audited papers are OpenAI's. The auditor, Claude, is a model of Anthropic, a competitor of OpenAI. Every verdict is given with the file and line it rests on, so that it can be checked without trusting the auditor.
>
> **A first task in a new domain.** The rules of the domain ([../../README.md](../../README.md)) were written for this pilot and may change.

## Result

| Group | Rows | `same` | `equivalent` | `special case` | `mismatch` | `not found` | `note: citation` |
|---|---|---|---|---|---|---|---|
| Cited text in `openai/math` | 14 | 6 | 0 | 5 | 0 | 0 | 3 |
| Cited text on arXiv | 20 | 11 | 2 | 3 | 0 | 0 | 4 |
| Together | 34 | 17 | 2 | 8 | 0 | 0 | 7 |

The two groups are kept apart because they are not alike: in the first the citing and the cited paper come from the same release, in the second the cited paper is independent of it.

Every cited number was found, in the version read, on a statement of the kind the citation names. Of the 27 scored rows, none attributes to the cited place more than it states. `mihenk_measure.py --domain citations` reports coverage 27/27 and fidelity 27/27; with the seven notes left out of the score, as everywhere in Mihenk.

This is a statement about 34 selected citations, not about the papers' bibliographies as a whole.

## Scope

Four papers of `openai/math`:

| Paper | File | Read at | Blob | Rows |
|---|---|---|---|---|
| The extended Riemann hypothesis for Dedekind zeta functions | `preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex` | `0a7d702b` | `d2783a3c` | C01–C09 |
| Vojta's conjecture and strong Bombieri–Lang | `preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex` | `0a7d702b` | `4db3eaad` | C10–C20 |
| The abc conjecture | `preprints/The-abc-conjecture-December-11-2026/build/main.tex` | `0a7d702b` | `c6e8f56d` | C21–C28 |
| Beal's conjecture and primes of order three | `preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex` | `d8a83e95` | `45b9668f` | C29–C34 |

Commits: `0a7d702ba75db81ba09de7600adeefcd637588c1` (12 December 2026) and `d8a83e95f2784780115951f4e26343f0de305676` (14 December 2026). Licence of the repository: Apache License 2.0.

**Selection rule, applied mechanically.** A citation is selected if (a) it is a `\cite` with a bracketed locator that names a Theorem, Lemma, Proposition or Corollary, (b) its bibliography entry links to `openai/math` or gives an arXiv number, and (c) it is the first such citation of that key in the paper. This gives 34. Citations without a locator, citations of books and of journal articles without an arXiv number, and later citations of a key already selected are outside the task.

## Targets

**`openai/math`.** A cited paper of the repository is read at the commit at which the citing paper was read (the bibliographies link to `blob/main`). The cited abc paper (row C29) is byte-identical at the two commits. Each row gives the blob.

**arXiv.** 19 papers (one is cited by two of the four papers). Each row gives the version read, the version the citation names, the latest version on 2026-12-19, the licence shown by arXiv, and the SHA-256 of the source as downloaded. Six citations name no version (rows C09, C12, C13, C17, C22, C24); for these the latest version at the date of the citing paper was read, which in each case is also the latest version on 2026-12-19. No paper is marked withdrawn on its arXiv abstract page. Three citations give a DOI (rows C30, C31, C32); the Crossref records of these three list no update or retraction notice. For the other rows retraction databases were not checked.

The cited texts are not in this repository. To re-check the locations, put them next to the `mihenk` folder:

```
any-folder/
  mihenk/
  openai-math/              git clone https://github.com/openai/math openai-math
                            git -C openai-math checkout 0a7d702ba75db81ba09de7600adeefcd637588c1
  openai-math-d8a83e95/     a second clone, at d8a83e95f2784780115951f4e26343f0de305676 (row C29)
  arxiv-sources/            one folder per paper and version, named as in column target_file
```

A folder of `arxiv-sources` holds the unpacked source of `https://arxiv.org/src/<number>v<n>`; its name is the arXiv number with the version, `/` written as `_` (`math_0508332v3`). Where arXiv serves the source as a single TeX file, save it as `main.tex` (this is so for hep-th/0407082v1, 1408.4308v2, 1011.3636v2, math/0405285v1, 2406.05083v1, math/0408168v1, 1103.1979v1 and math/0702766v1). Two of these files are Latin-1, not UTF-8; the checker reads them as such.

```
python3 scripts/check_table.py --domain citations --quiet
```

With all targets present: PASS 34. Without them the rows are UNVERIFIED and the run ends with exit code 3.

## Method

1. Each cited number was located in the TeX source and confirmed against the PDF of the version read. In two sources a count of theorem environments alone lands on a different statement, because other environments or a macro advance the same counter (rows C09, C17); the PDF decides.
2. A blind pass by a separate agent read the 34 citing passages and the sources, without our reading. Our own reading was written to a file before the blind result was opened.
3. The two readings were compared and the rows written. `target_line` is the line on which the cited statement begins or carries its label; `needle` is a label or a few words on that line.
4. For `same` and `equivalent` both directions are written in the comment: what the citing sentence takes from the source, and what the source says beyond it.

**Reading of the verdicts here.** `special case`: the cited statement is more general than what the citing sentence takes from it (a fixed parameter, one instance, a narrower hypothesis, a planar case). `equivalent`: the two agree after a step that is named in the row and is our reading. `note: citation`: the citing sentence points to the place or describes it and attributes no statement to it; the row records that the place exists and is on the topic named.

## What the rows say

- **Pointers and descriptions (7 notes).** C06, C07, C08, C28 are "see" pointers; C04, C09 and C33 name a source for a deduction or a comparison that the citing paper makes itself. In each the cited place exists and is on the topic. What the citing paper builds on it was not checked.
- **The planar formula is next to the theorem, not in it (C02; also C16, C27).** The ERH paper cites Theorem 5.3 of the Euclidean-geometry paper for a half-perimeter value. The theorem is stated through the mean width in every dimension; the half-perimeter form stands two pages later. The two sister papers cite the same result as "Theorem 5.3 and p. 27", which covers both places.
- **A value given as an example is not written in the cited theorem (C15, C25).** The adelic comparison theorem is cited for a functional and its rules, which the theorem states. The value "distance times log m" for an identity matrix, given right after, follows from the theorem's first item with the remark that precedes it.
- **Applications of a general statement (C03, C05, C21, C22, C29, C34).** The cited statement is more general than its use: an equality cited for its lower bound, a formula applied to one subgroup, a general inequality used for one curve, a weaker hypothesis, one value of a parameter, a restriction to nonzero solutions.
- **A composition (C11).** The resolution used follows from the two cited theorems applied one after the other; neither states it alone. The composition is our reading.
- **Two rows equal after a named step (C20, C31).** A projection-formula step and a change from very ample to ample (C20); a change of signs (C31). Both steps are our reading.
- **Mutual citation.** The Vojta paper and the abc paper cite each other (rows C10 and C21): 74 `\cite` commands with the abc paper's key in the Vojta paper, 7 with the Vojta paper's key in the abc paper. The task records this and draws no conclusion from it.

## Comparison with the blind pass

The two readings gave the same verdict in 24 of 34 rows. Neither found a `mismatch` or a `not found`. Of the ten rows that differed, all between neighbouring verdicts, four follow the blind pass (C05, C07, C11, C31) and six keep our reading (C02, C04, C09, C15, C25, C33). In C15 and C25 the blind pass's observation about the example value was added to the comment. The blind pass also compiled the Euclidean-geometry source to confirm the page number in rows C16 and C27; we read it from the repository's `paper.pdf`.

## Not evaluated

- Whether any cited statement is true, or any proof correct.
- Whether the citing papers use the cited statements correctly beyond the sentence that carries the citation.
- Journal versions: where a citation gives both a journal reference and an arXiv number, the arXiv version was read. The journal numbering was not checked (see row C17).
- Citations outside the selection rule.
- Retraction databases, except Crossref for the three citations with a DOI.
