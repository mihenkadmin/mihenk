#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Compute the four numbers of the Mihenk measure v0 for claims tables (see METHOD.md).

Unit: one check row (a claim linked to one target location). Rows that point into the dataset (lean-math: Shore
decls.csv.gz) are companion rows, not checks. Only rows with a scored verdict count:
  scored    = same, equivalent, equivalent (inside another statement), special case, mismatch, not found, not searched
  located   = scored minus (not found, not searched)
  faithful  = located minus mismatch

  coverage        = located / scored
  fidelity        = faithful / located
  mismatches      = number of rows with verdict "mismatch"
  statements      = distinct claims behind the check rows (id with any trailing -a, -b, ... removed)
  main-path share = among located rows that have a dataset companion row (id + "-shore"), the share whose companion
                    says in_cone=true. "n/a" when no located row has a companion (e.g. compact-edition tables:
                    Shore covers the original archive only).

Development maps (a task whose Type in the domain's tasks/README.md is "development map") compare two Lean
developments step by step. They have no coverage or fidelity: for them the script prints the number of rows
and the count of each label, on a line marked "development map", and nothing else.

Usage:
  python3 scripts/mihenk_measure.py [--domain lean-math] [--csv TABLE ...] [--by-prefix]
  --by-prefix  also report per source, grouping rows by the letters at the start of their id (Z1-a -> Z).
"""
import argparse, csv, glob, os, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCORED = ['same', 'equivalent', 'equivalent (inside another statement)', 'special case', 'mismatch',
          'not found', 'not searched']
DATASET = 'decls.csv.gz'


def rid(r):
    return (r.get('id') or r.get('claim_id') or '').strip()


def measure(rows):
    shore = {rid(r): r for r in rows if r.get('file', r.get('target_file', '')).strip() == DATASET}
    checks = [r for r in rows if r.get('file', r.get('target_file', '')).strip() != DATASET
              and (r.get('category') or r.get('verdict', '')).strip() in SCORED]
    cat = collections.Counter((r.get('category') or r.get('verdict')).strip() for r in checks)
    scored = len(checks)
    located = scored - cat['not found'] - cat['not searched']
    faithful = located - cat['mismatch']
    with_comp = [r for r in checks if (r.get('category') or r.get('verdict')).strip() not in ('not found', 'not searched')
                 and (rid(r) + '-shore') in shore]
    on_path = sum(1 for r in with_comp if 'in_cone=true' in shore[rid(r) + '-shore'].get('checked_claim', ''))
    statements = len({re.sub(r'(-[a-z])+$', '', rid(r)) for r in checks})
    return {
        'checks': scored, 'statements': statements, 'counts': dict(cat),
        'coverage': (located, scored), 'fidelity': (faithful, located), 'mismatches': cat['mismatch'],
        'main_path': (on_path, len(with_comp)),
    }


def task_types(domain):
    """Task folder -> Type cell of the domain's tasks/README.md table ('' if absent)."""
    path = os.path.join(ROOT, 'domains', domain, 'tasks', 'README.md')
    out = {}
    if not os.path.exists(path):
        return out
    for line in open(path, encoding='utf-8'):
        m = re.match(r'\|\s*\[([^\]]+)\]\([^)]*\)\s*\|\s*([^|]*)\|', line)
        if m:
            out[m.group(1).strip()] = m.group(2).strip().strip('*').strip()
    return out


def report_map(name, rows):
    labels = collections.Counter((r.get('verdict') or '').strip() for r in rows)
    print('%-40s development map | rows %3d | %s'
          % (name, len(rows), ', '.join('%s %d' % (k, v) for k, v in sorted(labels.items()))))


def fmt(pair):
    a, b = pair
    return 'n/a' if b == 0 else '%d/%d = %.0f%%' % (a, b, 100.0 * a / b)


def report(name, m):
    print('%-40s checks %3d (statements %3d) | coverage %-16s | fidelity %-16s | mismatches %d | main-path share %s'
          % (name, m['checks'], m['statements'], fmt(m['coverage']), fmt(m['fidelity']), m['mismatches'], fmt(m['main_path'])))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--domain', default='lean-math')
    ap.add_argument('--csv', nargs='*')
    ap.add_argument('--by-prefix', action='store_true')
    a = ap.parse_args()
    tables = a.csv or sorted(glob.glob(os.path.join(ROOT, 'domains', a.domain, 'tasks', '*', 'table.csv')))
    types = task_types(a.domain)
    for t in tables:
        rows = list(csv.DictReader(open(t, encoding='utf-8-sig')))
        name = os.path.basename(os.path.dirname(t))
        if 'development map' in types.get(name, '').lower():
            report_map(name, rows)
            continue
        m = measure(rows)
        report(name, m)
        print('    verdicts:', ', '.join('%s %d' % (k, m['counts'].get(k, 0)) for k in SCORED if m['counts'].get(k)))
        uns = collections.Counter((r.get('category') or r.get('verdict') or '').strip() for r in rows
                                  if r.get('file', r.get('target_file', '')).strip() != DATASET
                                  and (r.get('category') or r.get('verdict') or '').strip() not in SCORED)
        if uns:
            print('    not scored:', ', '.join('%s %d' % (k, v) for k, v in sorted(uns.items())))
        if a.by_prefix:
            groups = collections.defaultdict(list)
            for r in rows:
                pre = re.match(r'[A-Za-z]+', rid(r))
                groups[pre.group(0) if pre else rid(r)].append(r)
            for g in sorted(groups):
                gm = measure(groups[g])
                if gm['checks']:
                    report('  ' + g, gm)


if __name__ == '__main__':
    main()
