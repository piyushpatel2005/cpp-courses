"""Run with InterCourses backend venv. Read-only course acceptance."""
from pathlib import Path
import sys, json, re, hashlib
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT.parents[1] / 'intercourses'
sys.path.insert(0, str(APP / 'backend/src'))
from app.content.loader import ContentLoader, split_front_matter

plan = json.loads((ROOT / '.authoring/inventory.json').read_text())
loader = ContentLoader(ROOT.parent, content_scan_root=ROOT)
courses = loader.load_courses()
assert len(courses) == 1, [c.slug for c in courses]
course = courses[0]
assert course.slug == ROOT.name and course.title == 'C++ Programming'
assert [m.slug for m in course.modules] == [m['slug'] for m in plan]
report = {'course': course.slug, 'modules': [], 'hashes': {}}
all_slugs = []
counts = Counter()
for module, expected in zip(course.modules, plan):
    assert module.sort_order == expected['order']
    assert [l.slug for l in module.lessons] == [l['slug'] for l in expected['lessons']], module.slug
    assert 1 < len(module.lessons) <= 20
    assert module.quiz and len(module.quiz.questions) == 4, module.slug
    assert [q.id for q in module.quiz.questions] == ['q01', 'q02', 'q03', 'q04']
    for q in module.quiz.questions:
        assert q.type == 'single_choice' and len(q.options) == 3
        assert q.correct in [o.id for o in q.options]
        assert q.explanation and q.body_markdown
    rows = []
    for lesson, lp in zip(module.lessons, expected['lessons']):
        path = ROOT / expected['directory'] / lp['directory'] / 'lesson.md'
        assert lesson.content_path == str(path.relative_to(ROOT.parent))
        assert path.is_file() and lesson.slug == lp['slug'] and lesson.sort_order == lp['order']
        assert lesson.lesson_type == lp['type'], (path, lesson.lesson_type)
        assert not re.search(r'demo|exercise', lesson.title + ' ' + lesson.slug, re.I), path
        assert lesson.summary and lesson.seo_title and lesson.seo_description and lesson.seo_keywords, path
        assert lesson.language == 'cpp' and lesson.runtime == 'pyodide', path
        assert not lesson.draft
        body = lesson.body_markdown
        counts[lesson.lesson_type] += 1
        all_slugs.append(lesson.slug)
        tasks = []
        if lesson.lesson_type == 'coding':
            assert [f.path for f in lesson.code_files] == ['main.cpp'], path
            assert [f.path for f in lesson.solution_code_files] == ['main.cpp'], path
            assert lesson.test_code and not lesson.pytest_code
            assert not lesson.validation_rules, path
            assert '## Your Tasks' in body, path
            taskpart = body.split('## Your Tasks', 1)[1].split('\n## ', 1)[0]
            tasks = re.findall(r'^\d+\.\s+(.+)$', taskpart, re.M)
            test_count = len(re.findall(r'^test\s*\(', lesson.test_code, re.M))
            assert len(tasks) == test_count and tasks, (path, len(tasks), test_count)
            assert lesson.code_files[0].content == (path.parent / 'main.cpp').read_text()
            assert lesson.solution_code_files[0].content == (path.parent / 'solution/main.cpp').read_text()
            assert lesson.code_files[0].content != lesson.solution_code_files[0].content
            assert (path.parent / 'files.yaml').is_file()
            for code in [lesson.code_files[0].content, lesson.solution_code_files[0].content]:
                stripped = re.sub(r'//[^\n]*|/\*.*?\*/', '', code, flags=re.S)
                prohibited = re.search(r'\b(std::cin|std::random_device|std::shared_ptr|std::weak_ptr|std::optional|std::string_view|std::span|std::format|std::thread|std::fstream|std::ifstream|std::ofstream)\b|\bif\s+constexpr\b|\bthrow\s', stripped)
                assert not prohibited, (path, prohibited.group() if prohibited else '')
        else:
            assert not lesson.code_files and not lesson.solution_code_files and not lesson.test_code
            assert not lesson.hints and '## Your Tasks' not in body
        run_blocks = re.findall(r'^```(?:cpp|c\+\+)\s+run\s*\n(.*?)^```', body, re.M | re.S)
        if run_blocks:
            assert [b.index for b in lesson.interactive_tests] == list(range(len(run_blocks))), path
        for image in re.findall(r'!\[.*?\]\(([^\s)]+)', body):
            assert not image.startswith(('http:', 'https:', '../')), (path, image)
            assert (path.parent / image).is_file(), (path, image)
        rows.append({'slug': lesson.slug, 'title': lesson.title, 'type': lesson.lesson_type, 'tasks': len(tasks), 'words': len(body.split())})
    report['modules'].append({'slug': module.slug, 'lessons': rows, 'quiz_questions': len(module.quiz.questions)})
assert len(all_slugs) == len(set(all_slugs)), 'duplicate lesson slugs'
actual = {str(p.parent.relative_to(ROOT)) for p in ROOT.glob('[0-9]*/*/lesson.md')}
wanted = {m['directory'] + '/' + l['directory'] for m in plan for l in m['lessons']}
assert actual == wanted, {'extra': sorted(actual-wanted), 'missing': sorted(wanted-actual)}
for p in ROOT.rglob('*'):
    if p.is_file() and '.authoring' not in p.parts:
        report['hashes'][str(p.relative_to(ROOT))] = hashlib.sha256(p.read_bytes()).hexdigest()
report['counts'] = dict(counts)
report['lesson_count'] = len(all_slugs)
report['quiz_count'] = sum(len(m.quiz.questions) for m in course.modules)
output = Path(sys.argv[1]) if len(sys.argv)>1 else Path('/Users/piyush.patel/.hermes/profiles/curriculum-dev/cache/scratch/cpp-course-build/structure-results.json')
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps({k:v for k,v in report.items() if k not in ['hashes','modules']}, indent=2))
print('All planned lesson identities, types, tasks, quizzes, source files and assets passed backend-loader checks.')
