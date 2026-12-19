# SPDX-License-Identifier: MIT
"""Mihenk domain plugin: citations (does a cited statement say what the citing text says it does?).

The source of a row is the citing sentence; the target is the cited statement, at a fixed version.

Targets in this domain:
  openai    openai/math (Apache-2.0), commit 0a7d702b; rows whose target_work names openai/math. Clone it next to
            the mihenk folder as openai-math.
  openai-d8a83e95
            openai/math at commit d8a83e95; rows whose target_work names openai/math and whose target_version
            names d8a83e95. A second clone, next to the first, as openai-math-d8a83e95.
  arxiv     TeX sources from arXiv, one folder per paper and version, in a folder arxiv-sources next to the mihenk
            folder; rows whose target_work names arXiv. The sources are not in this repository; the task README
            says how to fetch them and how the folders are named.
Without a target the rows are UNVERIFIED (file not found), never FAIL.
This domain has no dataset rows.
"""
import os

DEFAULT_ROOTS = {  # relative to the mihenk folder
    'openai': os.path.join('..', 'openai-math'),
    'openai-d8a83e95': os.path.join('..', 'openai-math-d8a83e95'),
    'arxiv': os.path.join('..', 'arxiv-sources'),
}


def target_of(row):
    work = (row.get('target_work') or '').strip().lower()
    version = (row.get('target_version') or '').strip().lower()
    if 'arxiv' in work:
        return 'arxiv'
    return 'openai-d8a83e95' if 'd8a83e95' in (work + ' ' + version) else 'openai'


def resolve(row, roots, file_):
    return os.path.join(roots[target_of(row)], *file_.split('/'))


def is_dataset_row(file_):
    return False


def dataset_rows(names, roots):
    return None


def dataset_canonical(rec):
    return ''


def dataset_judge(rec, claim):
    return None, 'no dataset in this domain'
