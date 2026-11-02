from pathlib import Path
import concurrent.futures, hashlib, json, os, re, subprocess, sys
import yaml

ROOT = Path('/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming')
REPORT = ROOT / '.authoring/batch-01-03'
SCRATCH = Path('/Users/piyush.patel/.hermes/profiles/curriculum-dev/cache/scratch/cpp-batch-01-03-native')
SCRATCH.mkdir(parents=True, exist_ok=True)
modules = json.loads((ROOT / '.authoring/inventory.json').read_text())[:3]
vectors = json.loads((REPORT / 'test-vectors.json').read_text())
app = Path('/Users/piyush.patel/IdeaProjects/intercourses/frontend/src/components/layout/LearnWorkspace.tsx').read_text()
assert 'if (a !== b)' in app
harness = r'''
const fs = require('node:fs');
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const pending = [];
const assert = { equal: (a, b, m) => {
    if (a !== b) {
        const e = new Error(m ?? `Expected ${JSON.stringify(b)} but got ${JSON.stringify(a)}`);
        e.name = 'AssertionError';
        throw e;
    }
}};
new Function('OUTPUT', 'assert', 'test', input.tests)(input.output, assert, (name, fn) => pending.push({name, fn}));
const results = pending.map(({name, fn}) => {
    try { fn(); return {name, passed: true}; }
    catch (e) { return {name, passed: false, message: e.message}; }
});
process.stdout.write(JSON.stringify(results));
'''
(SCRATCH / 'evaluate.cjs').write_text(harness)

def run_native(code, ident):
    folder = SCRATCH / ident
    folder.mkdir(parents=True, exist_ok=True)
    source = folder / 'main.cpp'
    source.write_text(code)
    compile_run = subprocess.run(['clang++', '-std=c++14', '-Wall', '-Wextra', '-pedantic-errors', str(source), '-o', str(folder / 'program')], capture_output=True, text=True, timeout=45)
    if compile_run.returncode:
        raise AssertionError((ident, compile_run.stderr))
    result = subprocess.run([str(folder / 'program')], capture_output=True, text=True, timeout=5)
    assert result.returncode == 0, (ident, result.returncode, result.stderr)
    return {'id': ident, 'stdout': result.stdout, 'stderr': result.stderr, 'compiler_diagnostics': compile_run.stderr, 'exit_code': result.returncode, 'sha256': hashlib.sha256(code.encode()).hexdigest()}

def assess(entry):
    lesson = ROOT / entry['lesson']
    assert (lesson / 'main.cpp').read_text() == entry['prefixes'][0]
    assert (lesson / 'solution/main.cpp').read_text() == entry['prefixes'][-1]
    tests = (lesson / 'test.js').read_text()
    records = []
    for prefix, code in enumerate(entry['prefixes']):
        name = entry['lesson'].replace('/', '__') + '__prefix-' + str(prefix)
        result = run_native(code, name)
        process = subprocess.run(['node', str(SCRATCH / 'evaluate.cjs')], input=json.dumps({'tests': tests, 'output': result['stdout'] + result['stderr']}), text=True, capture_output=True, timeout=10, check=True)
        result['tests'] = json.loads(process.stdout)
        actual = [r['passed'] for r in result['tests']]
        expected = [i < prefix for i in range(len(entry['outputs']))]
        assert actual == expected, (name, actual, expected)
        result['expected_vector'] = expected
        result['lesson'] = entry['lesson']
        result['prefix'] = prefix
        records.append(result)
    return records

structure = []
snippets = []
for module in modules:
    for lesson in module['lessons']:
        d = ROOT / module['directory'] / lesson['directory']
        text = (d / 'lesson.md').read_text()
        _, front, body = text.split('---', 2)
        meta = yaml.safe_load(front)
        for key, expected in [('slug', lesson['slug']), ('order', lesson['order']), ('lesson_type', lesson['type']), ('language', 'cpp'), ('runtime', 'pyodide')]:
            assert meta[key] == expected, (d, key)
        assert not re.search(r'\b(demo|exercise)\b', meta['title'], re.I)
        assert not re.search(r'demo|exercise', meta['slug'], re.I)
        assert all(meta[k] for k in ['summary', 'seo_title', 'seo_description', 'seo_keywords'])
        record = {'lesson': str(d.relative_to(ROOT)), 'type': lesson['type'], 'body_words': len(body.split())}
        if lesson['type'] == 'coding':
            tasks = re.findall(r'^\d+\. ', body.split('## Your Tasks\n', 1)[1], re.M)
            tests = re.findall(r'^test\(', (d / 'test.js').read_text(), re.M)
            assert len(tasks) == len(tests) >= 1
            assert yaml.safe_load((d / 'files.yaml').read_text()) == {'files': [{'path': 'main.cpp'}]}
            record['tasks'] = len(tasks)
            assert 'cpp run' not in body
        else:
            assert not (d / 'main.cpp').exists()
            assert not (d / 'test.js').exists()
            assert '## Your Tasks' not in body
        for n, match in enumerate(re.finditer(r'```cpp( run)?\n(.*?)\n```', body, re.S)):
            snippet = {'id': str(d.relative_to(ROOT)).replace('/', '__') + '__fence-' + str(n), 'code': match.group(2) + '\n'}
            if match.group(1):
                snippet['expected'] = yaml.safe_load((d / 'tests.yaml').read_text())['blocks'][0]['expected_output']
            snippets.append(snippet)
        structure.append(record)
    qdir = ROOT / module['directory'] / 'quiz'
    assert len(list(qdir.glob('q*.md'))) == 4
    yaml.safe_load((qdir / 'index.yaml').read_text())
    for path in sorted(qdir.glob('q*.md')):
        _, front, body = path.read_text().split('---', 2)
        meta = yaml.safe_load(front)
        assert meta['type'] == 'single_choice'
        assert [o['id'] for o in meta['options']] == ['a','b','c']
        assert meta['correct'] in ['a','b','c'] and isinstance(meta['explanation'], str)
        for n, code in enumerate(re.findall(r'```cpp\n(.*?)\n```', body, re.S)):
            if 'int main()' not in code:
                code = '#include <iostream>\nint main() {\n' + code + '\nreturn 0;\n}'
            snippets.append({'id': str(path.relative_to(ROOT)).replace('/', '__') + '__fence-' + str(n), 'code': code + '\n'})

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    native = [r for group in pool.map(assess, vectors) for r in group]
(REPORT / 'native-results.json').write_text(json.dumps(native, indent=2) + '\n')

def verify_snippet(snippet):
    result = run_native(snippet['code'], snippet['id'])
    if 'expected' in snippet:
        assert result['stdout'].strip() == snippet['expected']
        result['expected_output'] = snippet['expected']
    return result
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    inline = list(pool.map(verify_snippet, snippets))
(REPORT / 'inline-results.json').write_text(json.dumps(inline, indent=2) + '\n')
(REPORT / 'structure-results.json').write_text(json.dumps(structure, indent=2) + '\n')
summary = {'lessons': len(structure), 'coding_lessons': len(vectors), 'interactive_lessons': sum(x['type']=='interactive' for x in structure), 'informational_lessons': sum(x['type']=='informational' for x in structure), 'quizzes': len(modules), 'questions': len(modules)*4, 'task_checks': sum(x.get('tasks',0) for x in structure), 'native_coding_runs': len(native), 'inline_and_quiz_runs': len(inline), 'starter_vectors_all_false': True, 'solution_vectors_all_true': True, 'every_cumulative_prefix_verified': True, 'scratch': str(SCRATCH)}
(REPORT / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
print(json.dumps(summary, indent=2))
