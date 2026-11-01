from pathlib import Path
import json, subprocess, concurrent.futures, hashlib

ROOT = Path('/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming')
REPORT = ROOT / '.authoring/batch-01-03'
SCRATCH = Path('/Users/piyush.patel/.hermes/profiles/curriculum-dev/cache/scratch/cpp-batch-01-03-native/edge-cases')
SCRATCH.mkdir(parents=True, exist_ok=True)
CASES = []

def case(slug, changes, expected):
    module = ROOT / '03-decisions'
    directory = next(d for d in module.iterdir() if d.is_dir() and d.name.endswith('-' + slug))
    code = (directory / 'solution/main.cpp').read_text()
    for old, new in changes:
        assert code.count(old) == 1
        code = code.replace(old, new)
    CASES.append({'lesson': str(directory.relative_to(ROOT)), 'changes': changes, 'code': code, 'expected': expected})

case('choose-with-if', [('int chairs = 8;', 'int chairs = 10;')], 'Enough chairs\n')
case('choose-an-alternative', [('int booked = 12;', 'int booked = 11;')], 'Places available\n')
case('choose-an-alternative', [('int booked = 12;', 'int booked = 13;')], 'Fully booked\n')
for age, category in [(0, 'Child'), (12, 'Child'), (13, 'Teen'), (17, 'Teen'), (18, 'Adult'), (30, 'Adult')]:
    case('choose-between-ranges', [('int age = 13;', f'int age = {age};')], f'Category: {category}\n')
for value, expected in [(1, 'Welcome desk'), (2, 'Craft table'), (9, 'Ask a volunteer')]:
    case('select-with-switch', [('int sessionCode = 2;', f'int sessionCode = {value};')], f'Session: {expected}\n')
case('pick-a-short-result', [('bool hasBooking = false;', 'bool hasBooking = true;')], 'Go to: Check-in desk\n')
for age, member in [(17, True), (17, False), (18, True), (18, False)]:
    base = 600 if age < 18 else 1000
    discount = 100 if member else 0
    final = base - discount
    case('price-a-ticket', [('int age = 16;', f'int age = {age};'), ('bool member = true;', 'bool member = ' + str(member).lower() + ';')], f'Base cents: {base}\nDiscount cents: {discount}\nTicket: ${final/100:.2f}\n')

# Evaluate the candidate expressions in the code-dependent logic quiz.
CASES.append({'lesson': '03-decisions/quiz/q02.md', 'changes': [], 'code': '#include <iostream>\nint main() {\n bool registered = true;\n bool hasBadge = false;\n std::cout << std::boolalpha << (registered && hasBadge) << "\\n" << (!registered) << "\\n" << (registered || hasBadge) << "\\n";\n return 0;\n}\n', 'expected': 'false\nfalse\ntrue\n'})

def run(item):
    n, c = item
    folder = SCRATCH / str(n)
    folder.mkdir(exist_ok=True)
    (folder / 'main.cpp').write_text(c['code'])
    p = subprocess.run(['clang++', '-std=c++14', '-Wall', '-Wextra', '-pedantic-errors', str(folder / 'main.cpp'), '-o', str(folder / 'program')], capture_output=True, text=True, timeout=45)
    assert p.returncode == 0, p.stderr
    r = subprocess.run([str(folder / 'program')], capture_output=True, text=True, timeout=5)
    assert r.returncode == 0 and r.stdout == c['expected'] and r.stderr == '', (c, r)
    return {**c, 'stdout': r.stdout, 'stderr': r.stderr, 'compiler_diagnostics': p.stderr, 'passed': True}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    results = list(pool.map(run, enumerate(CASES)))
(REPORT / 'edge-case-results.json').write_text(json.dumps(results, indent=2) + '\n')
# Match output-prediction quiz answers to actual executions.
inline = {r['id']: r['stdout'] for r in json.loads((REPORT / 'inline-results.json').read_text())}
expected_quiz = {
 '01-first-steps__quiz__q01.md__fence-0': 'Welcome\n',
 '01-first-steps__quiz__q03.md__fence-0': '9\n',
 '01-first-steps__quiz__q04.md__fence-0': 'Open\n',
 '02-values-and-calculations__quiz__q02.md__fence-0': '4\n3\n',
 '02-values-and-calculations__quiz__q03.md__fence-0': '3.5\n',
 '02-values-and-calculations__quiz__q04.md__fence-0': '3.00\n',
 '03-decisions__quiz__q01.md__fence-0': 'false\n',
 '03-decisions__quiz__q03.md__fence-0': 'Standard\n',
 '03-decisions__quiz__q04.md__fence-0': 'Desk\n',
}
for key, expected in expected_quiz.items():
    assert inline[key] == expected, key
print(json.dumps({'additional_native_checks': len(results), 'quiz_output_predictions_checked': len(expected_quiz), 'all_passed': True}))
