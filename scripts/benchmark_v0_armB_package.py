#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Rebuild the Arm B material of benchmark v0 from local clones. Read-only on the clones.

The Arm B runs gave the auditor the Lean files that the 100 items point to, whole and line-numbered, split into
parts under 38 KB (so that a chat without code execution can read them), and the Shore rows for every declaration
in the original-archive files among them. Those files are copies of third-party source code, so they are not
stored in this repository; this script recreates them byte for byte. Compare with the SHA-256 sums in
domains/lean-math/benchmark/v0/README.md.

Default layout (paths relative to this script):
  ../../riemann-original           original archive, branch original, 40e56bab
  ../../grh-compact/grh-compact    compact edition, 72fead10
  ../../shore/decls.csv.gz         Shore rh-proof-dependencies v0.2.1

Usage:
  python3 scripts/benchmark_v0_armB_package.py [--out DIR] [--original DIR] [--compact DIR] [--decls FILE]
Writes armB_code_v0_part1.txt ... armB_code_v0_partN.txt and armB_shore_v0.csv into DIR (default: ./armB_v0).
"""
import argparse, csv, gzip, hashlib, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SET = os.path.join(ROOT, 'domains', 'lean-math', 'benchmark', 'v0', 'mutasyon_v0_set.csv')
COMMIT = {'riemann-original': '40e56bab', 'grh-compact': '72fead10'}
LIMIT = 38000
HEAD = ['Arm B code file for mutation test v0 (prepared 2026-11-29 UTC).',
        'It contains every repository file that an item in mutasyon_v0_set.csv points to, whole and unchanged.',
        'Each line is prefixed with its line number in the original file, then "| ". The prefix is not part of the code.',
        'riemann-original = riemann-original, branch original, commit 40e56bab.',
        'grh-compact = lsernau/grh-lean, folder grh-compact, commit 72fead10.',
        'Item paths (column path) match the part after "riemann-original/" or "grh-compact/".', '']


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out', default='armB_v0')
    ap.add_argument('--original', default=os.path.join(ROOT, '..', 'riemann-original'))
    ap.add_argument('--compact', default=os.path.join(ROOT, '..', 'grh-compact', 'grh-compact'))
    ap.add_argument('--decls', default=os.path.join(ROOT, '..', 'shore', 'decls.csv.gz'))
    a = ap.parse_args()
    base = {'riemann-original': a.original, 'grh-compact': a.compact}

    rows = list(csv.DictReader(open(SET, encoding='utf-8-sig')))
    files = sorted({('riemann-original' if r['repository'].startswith('riemann') else 'grh-compact', r['path'])
                    for r in rows})
    out = list(HEAD)
    for repo, p in files:
        L = open(os.path.join(base[repo], *p.split('/')), encoding='utf-8').read().split('\n')
        if L and L[-1] == '':
            L = L[:-1]
        out.append(f'===== FILE {repo}/{p} (commit {COMMIT[repo]}, {len(L)} lines) =====')
        out += [f'{i}| {s}' for i, s in enumerate(L, 1)]
        out.append(f'===== END {repo}/{p} =====\n')
    text = '\n'.join(out)

    head, rest = text.split('===== FILE ', 1)
    blocks = ['===== FILE ' + b for b in ('===== FILE ' + rest).split('===== FILE ')[1:]]
    blocks = [b.rstrip('\n') + '\n' for b in blocks]
    parts, cur, size = [], [], 0
    for b in blocks:
        s = len(b.encode())
        if cur and size + s > LIMIT:
            parts.append(cur); cur, size = [], 0
        cur.append(b); size += s
    parts.append(cur)

    os.makedirs(a.out, exist_ok=True)
    written = []
    for i, part in enumerate(parts, 1):
        hdr = head.replace('Arm B code file for mutation test v0',
                           'Arm B code file for mutation test v0, part %d of %d' % (i, len(parts)))
        fn = os.path.join(a.out, 'armB_code_v0_part%d.txt' % i)
        open(fn, 'w', encoding='utf-8').write(hdr + ''.join(part))
        written.append(fn)

    orig = {p for r, p in files if r == 'riemann-original'}
    keep = ['decl', 'kind', 'file', 'start_line', 'end_line', 'in_cone']
    csv.field_size_limit(10 ** 9)
    fn = os.path.join(a.out, 'armB_shore_v0.csv')
    with gzip.open(a.decls, 'rt', encoding='utf-8', newline='') as fh, open(fn, 'w', encoding='utf-8', newline='') as g:
        w = csv.writer(g)
        w.writerow(keep)
        for d in csv.DictReader(fh):
            if d['file'] in orig:
                w.writerow([d[k] for k in keep])
    written.append(fn)
    for fn in written:
        print(hashlib.sha256(open(fn, 'rb').read()).hexdigest(), os.path.basename(fn))


if __name__ == '__main__':
    main()
