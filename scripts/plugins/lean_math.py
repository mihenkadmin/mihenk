# SPDX-License-Identifier: MIT
"""Mihenk domain plugin: Lean mathematics (first case study: the Lean proofs of RH/GRH).

A plugin tells the generic checker two things:
  resolve(row, roots)  -> absolute path of the target file for a code row (or None)
  dataset_rows(names, roots) -> {name: record} for rows that point into a dataset instead of a file
and how to fingerprint and judge a dataset record.

Targets in this domain:
  original  riemann-original (leanprover-community/riemann-hypothesis, branch original), commit 40e56bab
  compact   lsernau/grh-lean, folder grh-compact, commit 72fead10
  dataset   Shore rh-proof-dependencies v0.2.1, decls.csv.gz (main path = in_cone)
"""
import csv, gzip, os, re

DATASET_FILE = 'decls.csv.gz'
DEFAULT_ROOTS = {  # relative to the mihenk folder
    'original': os.path.join('..', 'riemann-original'),
    'compact': os.path.join('..', 'grh-compact', 'grh-compact'),
    'dataset': os.path.join('..', 'shore', 'decls.csv.gz'),
}
SHORE_FIELDS = ('decl', 'file', 'start_line', 'end_line', 'in_cone')


def target_of(row):
    """'compact' or 'original' for a code row. Legacy rows use `edition`; new rows use `target_work`."""
    work = (row.get('target_work') or '').strip().lower()
    if work:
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
