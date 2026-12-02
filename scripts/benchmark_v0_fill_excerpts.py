#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Restore the original-archive code excerpts of benchmark v0 from your own clone. Read-only on the clone.

The original archive (riemann-original, commit 40e56bab) has no licence file, so the published set
domains/lean-math/benchmark/v0/mutasyon_v0_set.csv leaves `lean_text` empty for its 66 original-archive items.
domains/lean-math/benchmark/v0/excerpt_sources.csv records where each excerpt comes from (path, first line, number
of lines) and the SHA-256 of the exact excerpt. This script cuts the excerpts out of a local clone, checks every
SHA-256, and writes the complete set exactly as it was given to the auditors (its SHA-256 is printed; compare
with domains/lean-math/benchmark/v0/README.md).

Usage:
  python3 scripts/benchmark_v0_fill_excerpts.py [--original DIR] [--out FILE]
Defaults: --original ../riemann-original (next to the mihenk folder), --out mutasyon_v0_set_full.csv
"""
import argparse, csv, hashlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BENCH = os.path.join(ROOT, 'domains', 'lean-math', 'benchmark', 'v0')
EXPECTED = 'c6bb4e82445c893b97c1aa51fa1b26b9c476d67cdf23b1ba210d2238c59e198e'


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--original', default=os.path.join(ROOT, '..', 'riemann-original'))
    ap.add_argument('--out', default='mutasyon_v0_set_full.csv')
    a = ap.parse_args()

    with open(os.path.join(BENCH, 'mutasyon_v0_set.csv'), encoding='utf-8-sig', newline='') as fh:
        rd = csv.reader(fh)
        header = next(rd)
        rows = list(rd)
    src = {r['id']: r for r in csv.DictReader(open(os.path.join(BENCH, 'excerpt_sources.csv'), encoding='utf-8'))}
    i_id, i_txt = header.index('id'), header.index('lean_text')
    bad = 0
    for row in rows:
        s = src.get(row[i_id])
        if not s:
            continue
        p = os.path.join(a.original, *s['path'].split('/'))
        if not os.path.exists(p):
            print('missing file:', s['path']); bad += 1; continue
        L = open(p, encoding='utf-8').read().split('\n')
        a0, k = int(s['line_start']), int(s['line_count'])
        text = '\n'.join(L[a0 - 1:a0 - 1 + k]).rstrip()
        if hashlib.sha256(text.encode('utf-8')).hexdigest() != s['sha256']:
            print('SHA-256 mismatch:', row[i_id], s['path'], a0); bad += 1; continue
        row[i_txt] = text
    with open(a.out, 'w', encoding='utf-8-sig', newline='') as g:
        w = csv.writer(g)
        w.writerow(header)
        w.writerows(rows)
    got = hashlib.sha256(open(a.out, 'rb').read()).hexdigest()
    print('excerpts restored: %d, problems: %d' % (len(src) - bad, bad))
    print('SHA-256 of %s: %s' % (a.out, got))
    print('matches the set used in the runs' if got == EXPECTED else 'does NOT match the set used in the runs')
    return 0 if (bad == 0 and got == EXPECTED) else 1


if __name__ == '__main__':
    sys.exit(main())
