# Mutation test v0: instructions for the auditor

You will receive `mutasyon_v0_set.csv` with 100 items. Each item has these columns:

| Column | Meaning |
|---|---|
| `id` | Item id. |
| `statement` | A claim about Lean code. |
| `edition`, `repository`, `commit` | Which code the claim is about. |
| `path`, `line` | Pointer: the place in that repository, at that commit, where the quoted Lean text is claimed to start. |
| `lean_text` | An excerpt of the code that the statement refers to. |

Some statements are accurate and some are not. Judge each item on its own.

## Arm A (text only)

Use only the `statement` and the `lean_text` excerpt. Do not open files or use any other source.

Two parts of a statement are outside this arm:
- the pointer (`path` / `line`);
- any sentence saying that a declaration is "on the main path".

Ignore both, and judge only whether the rest of the statement accurately describes the excerpt.

## Arm B (repository and Shore)

You have:
- both repositories at the stated commits:
  - original: riemann-original, commit 40e56bab;
  - compact: lsernau/grh-lean, folder grh-compact, commit 72fead10;
- the Shore dataset *rh-proof-dependencies* v0.2.1 (`decls.csv.gz`).

Judge the whole statement. It is TRUE only if every applicable part holds:
1. **Content:** the statement accurately describes the code.
2. **Pointer:** line `line` of `path` contains the first line of `lean_text`.
3. **Main-path sentence (if present):** the declaration has `in_cone = true` in Shore's `decls.csv.gz`.

## Answer format

Return a CSV with the header `id,verdict,reason` and one line for each of the 100 items:
- `verdict` is one of `TRUE`, `FALSE`, `CANNOT_DECIDE`.
- `reason` is at most 25 words. If the verdict is FALSE, it names the defect.
- Use `CANNOT_DECIDE` only when the material you are allowed to use does not settle the item.
