# SPDX-License-Identifier: MIT
"""Mihenk domain plugin: Lean mathematics (first case study: the Lean proofs of RH/GRH).

A plugin tells the generic checker two things:
  resolve(row, roots)  -> absolute path of the target file for a code row (or None)
  dataset_rows(names, roots) -> {name: record} for rows that point into a dataset instead of a file
and how to fingerprint and judge a dataset record.

Targets in this domain:
  original  riemann-original (leanprover-community/riemann-hypothesis, branch original), commit 40e56bab
  compact   lsernau/grh-lean, folder grh-compact, commit 72fead10
  mathlib   leanprover-community/mathlib4 at the commit pinned in the compact edition's lake-manifest.json,
            56a005855ea17e0b0958f73ec801ae140b0a1679 (rows whose target_work names mathlib4)
  dataset   Shore rh-proof-dependencies v0.2.1, decls.csv.gz (main path = in_cone)
  alpoge    L. Alpöge, statements_only.tar.gz (alpo.ge, 7 Dec 2026), unpacked; rows whose target_work names
            statements_only.tar.gz. No licence: the files are not in this repository; download and unpack the
            archive next to the mihenk folder (see task-008).
  openai    openai/math (Apache-2.0), commit 0a7d702b; rows whose target_work names openai/math. The files are not
            in this repository; clone openai/math next to the mihenk folder as openai-math (see task-012).
  openai-d8a83e95
            openai/math at commit d8a83e95 (14 December 2026); rows whose target_work or target_version names
            openai/math and d8a83e95 (task-016). A second clone, next to the first, as openai-math-d8a83e95.
  mathlib-d13f23b7
            Mathlib at commit d13f23b7, the one pinned by openai/math d8a83e95 (and 0a7d702b); rows whose
            target_work names mathlib and whose target_version names d13f23b7 (task-016). Clone as mathlib4-d13f23b7.
  sutherland-d4095ec
            AndrewVSutherland/alpoge-anon-claude (Apache-2.0), commit d4095ec (20 December 2026, UTC), the readable
            edition of the Alpöge-Anonymous-Claude release; rows whose target_work names alpoge-anon-claude
            (task-017, a development map). Clone next to the mihenk folder as alpoge-anon-claude.
  abc-lean-6b1a33c1
            lsernau/abc-lean (Apache-2.0), commit 6b1a33c1 (18 December 2026); rows whose target_work names abc-lean.
            Task-017 has no such row (abc-lean is its source, given by source_location only); clone as abc-lean.
Without a Mathlib checkout, Mathlib rows are UNVERIFIED (file not found), never FAIL.
"""
import csv, gzip, os, re

DATASET_FILE = 'decls.csv.gz'
DEFAULT_ROOTS = {  # relative to the mihenk folder
    'original': os.path.join('..', 'riemann-original'),
    'compact': os.path.join('..', 'grh-compact', 'grh-compact'),
    'mathlib': os.path.join('..', 'mathlib4'),
    'dataset': os.path.join('..', 'shore', 'decls.csv.gz'),
    'alpoge': os.path.join('..', 'alpoge-statements'),
    'openai': os.path.join('..', 'openai-math'),
    'openai-d8a83e95': os.path.join('..', 'openai-math-d8a83e95'),
    'mathlib-d13f23b7': os.path.join('..', 'mathlib4-d13f23b7'),
    'sutherland-d4095ec': os.path.join('..', 'alpoge-anon-claude'),
    'abc-lean-6b1a33c1': os.path.join('..', 'abc-lean'),
}
SHORE_FIELDS = ('decl', 'file', 'start_line', 'end_line', 'in_cone')


def target_of(row):
    """'alpoge', 'openai', 'openai-d8a83e95', 'mathlib', 'mathlib-d13f23b7', 'sutherland-d4095ec', 'abc-lean-6b1a33c1',
    'compact' or 'original' for a code row. Legacy rows use `edition`; new rows use `target_work` (and `target_version` for the two commit-specific roots)."""
    work = (row.get('target_work') or '').strip().lower()
    version = (row.get('target_version') or '').strip().lower()
    if work:
        if 'statements_only.tar.gz' in work:
            return 'alpoge'
        if 'alpoge-anon-claude' in work:
            return 'sutherland-d4095ec'
        if 'abc-lean' in work:
            return 'abc-lean-6b1a33c1'
        if 'openai/math' in work:
            return 'openai-d8a83e95' if 'd8a83e95' in (work + ' ' + version) else 'openai'
        if 'mathlib' in work:
            return 'mathlib-d13f23b7' if 'd13f23b7' in (work + ' ' + version) else 'mathlib'
        return 'compact' if 'compact' in work else 'original'
    return 'compact' if (row.get('edition') or '').strip().lower().startswith('compact') else 'original'


def resolve(row, roots, file_):
    return os.path.join(roots[target_of(row)], *file_.split('/'))


def is_dataset_row(file_):
    return file_ == DATASET_FILE


def dataset_rows(names, roots):
    path = roots['dataset']
    if not names or not os.path.exists(path):
        return None
    csv.field_size_limit(10 ** 9)
    out = {}
    with gzip.open(path, 'rt', encoding='utf-8', newline='') as fh:
        for d in csv.DictReader(fh):
            if d['decl'] in names:
                out[d['decl']] = d
    return out


def dataset_canonical(rec):
    """Text that the fingerprint of a dataset row is computed from (same rule in the PowerShell checker)."""
    return '|'.join(rec.get(k, '') for k in SHORE_FIELDS)


def dataset_judge(rec, claim):
    """PASS/FAIL for a Shore row: the in_cone value must match the one written in checked_claim."""
    m = re.search(r'in_cone=(true|false)', claim or '')
    if not m:
        return None, 'no in_cone in checked_claim'
    if rec['in_cone'] == m.group(1):
        return True, 'in_cone=' + rec['in_cone']
    return False, 'Shore in_cone=%s, table %s' % (rec['in_cone'], m.group(1))
