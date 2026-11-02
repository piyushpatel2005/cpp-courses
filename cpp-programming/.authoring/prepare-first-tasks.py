"""Replay verified partial submissions without depending on TODO wording.

These are behavioral fixtures, not learner starters. Refuse changed assessments;
new tasks or program changes require newly authored and verified partial states.
"""
from pathlib import Path
import argparse
import json
import re

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = ROOT / '.authoring'
parser = argparse.ArgumentParser()
parser.add_argument('--out', type=Path, default=Path('/Users/piyush.patel/.hermes/profiles/curriculum-dev/cache/scratch/cpp-course-build'))
args = parser.parse_args()
args.out.mkdir(parents=True, exist_ok=True)
record = PRIVATE / 'final-verification'
partials = json.loads((record / 'first-task-expectations.json').read_text())
jobs = json.loads((record / 'runtime-inventory.json').read_text())['jobs']
refs = {job['id']: job for job in jobs if job['kind'] == 'solution'}
expected = set()
for test in ROOT.glob('[0-9]*/*/test.js'):
    parts = test.parent.relative_to(ROOT).parts
    key = '/'.join(re.sub(r'^\d+-', '', part) for part in parts) + '/solution'
    count = len(re.findall(r'^test\(', test.read_text(), re.M))
    if count <= 1:
        continue
    expected.add(key)
    assert key in refs and key in partials, f'Regenerate missing partial fixture: {key}'
    assert test.read_text().rstrip() == refs[key]['test_code'].rstrip(), f'Assessment changed; regenerate partial fixture: {key}'
    assert (test.parent / 'solution/main.cpp').read_text() == refs[key]['code'], f'Reference changed; regenerate partial fixture: {key}'
    assert partials[key]['expected_vector'] == [True] + [False] * (count - 1), key
assert set(partials) == expected, 'Partial inventory no longer matches all multi-task lessons'
(args.out / 'first-task-expectations.json').write_text(json.dumps(partials, indent=2) + '\n')
pattern = '^(?:' + '|'.join(re.escape(key) for key in partials) + ')$'
(args.out / 'first-task-selection.txt').write_text(pattern)
print(f'Prepared {len(partials)} verified first-task fixtures; current assessments and references match.')
