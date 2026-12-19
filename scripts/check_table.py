#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Mihenk checker: re-check every location in a claims table against the target sources. Read-only.

For each row of a table:
  code row     file + line + needle: is the row still pointing at the same line?
  dataset row  file = the domain's dataset (for lean-math: Shore decls.csv.gz): does the record still say what the
               table says (for lean-math: the in_cone value)?

Results:
  PASS        the target line (or dataset record) has the stored fingerprint, or, if the row has no fingerprint,
              the needle is on the stated line
  MOVED       the stored fingerprint is found on a different line: same text, new place (the check is stale but
              still true; the new line number is printed)
  CHANGED     the stored fingerprint is found nowhere: the target text changed; the check must be redone
  FAIL        no fingerprint and the needle is not on the stated line, or a dataset record contradicts the table,
              or a located row (a row that names a target file) is incomplete: no line number, neither
              fingerprint nor needle, or a dataset row whose checked_claim names no value
  UNVERIFIED  no location, or the target file / dataset is not available (never counted as FAIL)

A fingerprint is "sha256:" + the first 16 hex digits of SHA-256 over the UTF-8 text of the target line with
surrounding whitespace removed (for dataset rows: over the record's canonical text, see the plugin). A target file
that is not valid UTF-8 is read as Latin-1.

Columns read: id (or claim_id), file (or target_file), line (or target_line), needle, checked_claim, fingerprint,
category (or verdict), and
the plugin's own columns (lean-math: edition or target_work). Other columns are ignored.

Usage:
  python3 scripts/check_table.py [--domain lean-math] [--csv TABLE ...] [--root NAME=PATH ...] [--quiet]
                                 [--fill-fingerprints]
  Without --csv, every domains/<domain>/tasks/*/table.csv is checked.
  --fill-fingerprints writes a fingerprint into rows that PASS by needle and have none (the table is rewritten).
Exit code: 2 if a table is missing; otherwise 1 if a row FAILED or CHANGED; otherwise 3 if a located row is
UNVERIFIED (its target is not available); otherwise 0. MOVED alone gives 0.
"""
import argparse, csv, glob, hashlib, importlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, 'plugins'))


def fp(text):
    return 'sha256:' + hashlib.sha256(text.strip().encode('utf-8')).hexdigest()[:16]


def col(row, *names):
    for n in names:
        v = row.get(n)
        if v is not None and v != '':
            return v.strip()
    return ''


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--domain', default='lean-math')
    ap.add_argument('--csv', nargs='*')
    ap.add_argument('--root', action='append', default=[], help='override a target root, e.g. original=../repo')
    ap.add_argument('--quiet', action='store_true', help='print only rows that are not PASS, and the summary')
    ap.add_argument('--fill-fingerprints', action='store_true')
    a = ap.parse_args()

    plug = importlib.import_module(a.domain.replace('-', '_'))
    roots = {k: os.path.normpath(os.path.join(ROOT, v)) for k, v in plug.DEFAULT_ROOTS.items()}
    for kv in a.root:
        k, v = kv.split('=', 1)
        roots[k] = os.path.abspath(v)
    for k, v in roots.items():
        print('%-9s %s%s' % (k + ':', v, '' if os.path.exists(v) else '   (not found)'))

    tables = a.csv or sorted(glob.glob(os.path.join(ROOT, 'domains', a.domain, 'tasks', '*', 'table.csv')))
    for t in tables:
        if not os.path.exists(t):
            print('Table not found:', t)
            return 2
    tabs = []
    for t in tables:
        with open(t, encoding='utf-8-sig', newline='') as fh:
            rd = csv.DictReader(fh)
            tabs.append((t, rd.fieldnames, list(rd)))

    names = {col(r, 'needle') for _, _, rows in tabs for r in rows if plug.is_dataset_row(col(r, 'file', 'target_file'))}
    data = plug.dataset_rows(names, roots)

    cache = {}
    order = ['PASS', 'MOVED', 'CHANGED', 'FAIL', 'UNVERIFIED']
    grand = dict.fromkeys(order, 0)
    missing = {'file not found': 0, 'dataset not available': 0}
    for t, fields, rows in tabs:
        counts = dict.fromkeys(order, 0)
        filled = 0
        print('\n=== %s (%d rows)' % (os.path.relpath(t, ROOT), len(rows)))
        for r in rows:
            f, line, needle = col(r, 'file', 'target_file'), col(r, 'line', 'target_line'), col(r, 'needle')
            stored = col(r, 'fingerprint')
            res, why = 'UNVERIFIED', ''
            if not f:
                why = 'no location (%s)' % col(r, 'category', 'verdict')
            elif plug.is_dataset_row(f):
                if data is None:
                    why = 'dataset not available'
                    missing[why] += 1
                elif needle not in data:
                    res, why = 'FAIL', 'name not in dataset'
                else:
                    rec = data[needle]
                    ok, why = plug.dataset_judge(rec, col(r, 'checked_claim'))
                    now = fp(plug.dataset_canonical(rec))
                    if ok is None:
                        res = 'FAIL'
                    elif not ok:
                        res = 'FAIL'
                    elif stored and stored != now:
                        res, why = 'CHANGED', 'dataset record changed (' + why + ')'
                    else:
                        res = 'PASS'
                        if not stored and a.fill_fingerprints:
                            r['fingerprint'] = now; filled += 1
            else:
                p = plug.resolve(r, roots, f)
                if not os.path.exists(p):
                    why = 'file not found'
                    missing[why] += 1
                elif not re.fullmatch('[0-9]{1,9}', line):
                    res, why = 'FAIL', 'no line number'
                else:
                    if p not in cache:
                        with open(p, 'rb') as fh:
                            raw = fh.read()
                        try:
                            text = raw.decode('utf-8-sig')
                        except UnicodeDecodeError:  # older TeX sources are often Latin-1
                            text = raw.decode('latin-1')
                        L = text.replace('\r\n', '\n').replace('\r', '\n').split('\n')
                        cache[p] = (L, [fp(x) for x in L])
                    L, H = cache[p]
                    n = int(line)
                    if stored:
                        if 1 <= n <= len(L) and H[n - 1] == stored:
                            res, why = 'PASS', 'line %d (fingerprint)' % n
                        elif stored in H:
                            res, why = 'MOVED', 'same text now at line %d' % (H.index(stored) + 1)
                        else:
                            res, why = 'CHANGED', 'line %d: text changed' % n
                    elif not needle:
                        res, why = 'FAIL', 'empty needle'
                    elif 1 <= n <= len(L) and needle in L[n - 1].strip():
                        res, why = 'PASS', 'line %d (needle)' % n
                        if a.fill_fingerprints:
                            r['fingerprint'] = H[n - 1]; filled += 1
                    else:
                        res, why = 'FAIL', 'line %d: needle not found' % n
            counts[res] += 1
            if not a.quiet or res != 'PASS':
                print('%-11s %-34s %s' % (res, col(r, 'id', 'claim_id'), why))
        if filled:
            if 'fingerprint' not in fields:
                fields = fields + ['fingerprint']
            with open(t, 'w', encoding='utf-8', newline='') as g:
                w = csv.DictWriter(g, fieldnames=fields, lineterminator='\n')
                w.writeheader()
                w.writerows(rows)
            print('    fingerprints written: %d' % filled)
        print('--- ' + ', '.join('%s %d' % (k, counts[k]) for k in order))
        for k in order:
            grand[k] += counts[k]
    print('\n=== TOTAL: ' + ', '.join('%s %d' % (k, grand[k]) for k in order))
    n = sum(missing.values())
    if n:
        print('NO VERDICT: located rows not checked: %d (file not found %d, dataset not available %d). '
              'A target is not available; check that each target is present at the version named in the task README.'
              % (n, missing['file not found'], missing['dataset not available']))
    if grand['FAIL'] or grand['CHANGED']:
        return 1
    return 3 if n else 0


if __name__ == '__main__':
    sys.exit(main())
