from pathlib import Path
import sys,json,re,subprocess,concurrent.futures,hashlib
ROOT=Path('/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming')
REPORT=ROOT/'.authoring/batch-10-12'
SCRATCH=Path('/Users/piyush.patel/.hermes/profiles/curriculum-dev/cache/scratch/batch-10-12-native')
SCRATCH.mkdir(exist_ok=True)
sys.path.insert(0,'/Users/piyush.patel/IdeaProjects/intercourses/backend/src')
from app.content.loader import _load_lesson_dir,_load_module_quiz,_DEFAULT_CODE_EXTENSIONS,split_front_matter
inventory=json.loads((ROOT/'.authoring/inventory.json').read_text())
data=json.loads((REPORT/'authoring-data.json').read_text())
by_slug={d['slug']:d for d in data}
jobs=[]; loaded=[]; quiz_records=[]; file_paths=[]
for m in inventory:
    if m['order'] not in (10,11,12): continue
    for l in m['lessons']:
        p=ROOT/m['directory']/l['directory']; d=by_slug[l['slug']]
        assert str(p.relative_to(ROOT))==d['path']
        parsed=_load_lesson_dir(p,content_path=str((p/'lesson.md').relative_to(ROOT)),course_slug='cpp-programming',module_slug=m['slug'],code_extensions=_DEFAULT_CODE_EXTENSIONS)
        assert parsed and parsed.slug==l['slug'] and parsed.sort_order==l['order']
        assert parsed.lesson_type=='coding' and parsed.runtime=='pyodide' and parsed.language=='cpp'
        assert [f.path for f in parsed.code_files]==['main.cpp']
        assert [f.path for f in parsed.solution_code_files]==['main.cpp']
        assert parsed.test_code==(p/'test.js').read_text()
        raw=(p/'lesson.md').read_text(); meta,body=split_front_matter(raw)
        assert all(meta.get(k) for k in ['summary','seo_title','seo_description','seo_keywords'])
        tasks=re.findall(r'^\d+\. ',body.split('## Your Tasks')[1],re.M)
        test_count=len(re.findall(r'^test\(',parsed.test_code,re.M))
        assert len(tasks)==test_count==len(d['steps'])
        assert not re.search(r'```\w+ run',body)
        assert not re.search(r'demo|exercise',meta['title']+' '+meta['slug'],re.I)
        loaded.append({'path':d['path'],'slug':parsed.slug,'order':parsed.sort_order,'tasks':test_count,'prose_words':len(re.sub(r'```.*?```','',body,flags=re.S).split())})
        starter=(p/'main.cpp').read_text(); solution=(p/'solution/main.cpp').read_text()
        test=parsed.test_code
        jobs.append(dict(id=d['slug']+'--starter',source=starter,test=test,expected=[False]*test_count))
        jobs.append(dict(id=d['slug']+'--solution',source=solution,test=test,expected=[True]*test_count))
        partial=starter
        for n,step in enumerate(d['steps'],1):
            assert partial.count(step[1])==1,(d['slug'],step[1])
            partial=partial.replace(step[1],step[2])
            if n<test_count:
                jobs.append(dict(id=d['slug']+'--prefix-'+str(n),source=partial,test=test,expected=[True]*n+[False]*(test_count-n)))
        assert partial==solution,d['slug']
        for n,code in enumerate(re.findall(r'```cpp\n(.*?)```',body,re.S)):
            jobs.append(dict(id=d['slug']+'--example-'+str(n),source=code))
    quiz=_load_module_quiz(ROOT/m['directory'],'cpp')
    assert quiz and len(quiz.questions)==4
    for n,q in enumerate(quiz.questions,1):
        p=ROOT/m['directory']/'quiz'/('q%02d.md'%n)
        meta,body=split_front_matter(p.read_text())
        assert meta['type']=='single_choice' and meta['correct'] in ['a','b','c']
        assert [x['id'] for x in meta['options']]==['a','b','c'] and meta['explanation']
        quiz_records.append({'path':str(p.relative_to(ROOT)),'correct':meta['correct'],'options':meta['options']})
        for k,code in enumerate(re.findall(r'```cpp\n(.*?)```',body,re.S)):
            jobs.append(dict(id=m['slug']+'--quiz-'+str(n)+'-'+str(k),source=code))
    file_paths.extend(sorted(p for p in (ROOT/m['directory']).rglob('*') if p.is_file() and (p.name in {'lesson.md','main.cpp','test.js','files.yaml'} or p.parent.name=='quiz')))

node=r'''const fs = require('fs');
const input=JSON.parse(fs.readFileSync(0,'utf8'));
const results=[];
const assert={equal(a,b,m){if(a!==b)throw new Error(m||'Values differ');}};
const tests=[];
new Function('OUTPUT','assert','test',input.test)(input.output,assert,(name,fn)=>tests.push({name,fn}));
for(const t of tests){try{t.fn();results.push({name:t.name,pass:true});}catch(e){results.push({name:t.name,pass:false,error:e.message});}}
process.stdout.write(JSON.stringify(results));
'''
(SCRATCH/'check.cjs').write_text(node)
def execute(job):
    p=SCRATCH/job['id']; p.mkdir(exist_ok=True)
    source=p/'main.cpp'; source.write_text(job['source'])
    binary=p/'program'
    command=['clang++','-std=c++14','-pedantic-errors',str(source),'-o',str(binary)]
    built=subprocess.run(command,text=True,capture_output=True,timeout=45)
    result={k:v for k,v in job.items() if k not in ['source','test']}
    result.update(compile_command=command,compile_exit=built.returncode,diagnostics=built.stderr,source_sha256=hashlib.sha256(job['source'].encode()).hexdigest())
    if built.returncode:
        return result
    ran=subprocess.run([str(binary)],text=True,capture_output=True,timeout=5)
    result.update(run_exit=ran.returncode,stdout=ran.stdout,stderr=ran.stderr)
    if 'test' in job:
        checked=subprocess.run(['node',str(SCRATCH/'check.cjs')],input=json.dumps({'test':job['test'],'output':ran.stdout}),text=True,capture_output=True,timeout=5)
        assert checked.returncode==0,checked.stderr
        results=json.loads(checked.stdout)
        result['results']=results
        result['vector']=[r['pass'] for r in results]
        result['matched_expected']=result['vector']==job['expected']
    return result
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    results=list(pool.map(execute,jobs))
example_outputs = {
'introduce-a-class':'5', 'initialize-with-a-constructor':'7', 'protect-an-invariant':'0 6',
'read-a-const-object':'42', 'compose-small-objects':'18', 'share-a-class-constant':'12 1',
'copy-an-object':'Workshop Meeting', 'grant-a-friend-access':'17', 'build-a-basket':'8',
'follow-a-scope':'18', 'observe-a-destructor':'Inside\nEnd B\nEnd A\nOutside',
'allocate-and-release':'9\n1', 'own-with-unique-ptr':'16', 'transfer-ownership':'1\n11',
'prefer-the-rule-of-zero':'2 3', 'understand-iterators':'7\n9', 'sort-a-range':'8\n11\n14',
'find-and-count':'5\n2', 'write-a-lambda':'2', 'capture-a-value':'1', 'accumulate-a-total':'16',
'look-up-with-map':'5', 'keep-unique-values':'amber\nblue', 'stack-and-queue':'20 10',
'work-at-both-ends':'10\n20\n30\n40', 'insert-in-a-list':'10\n20\n30',
'organize-a-packing-list':'Office\nStudio'
}
quiz_outputs = {'classes--quiz-2-0':'6', 'classes--quiz-4-0':'2 3',
'ownership--quiz-1-0':'Inside\nDone\nOutside', 'ownership--quiz-3-0':'1 8',
'algorithms-and-containers--quiz-2-0':'0', 'algorithms-and-containers--quiz-4-0':'9 5'}
for r in results:
    if '--example-' in r['id']:
        r['expected_stdout']=example_outputs[r['id'].split('--example-')[0]]+'\n'
    elif '--quiz-' in r['id']:
        r['expected_stdout']=quiz_outputs[r['id']]+'\n'
    if 'expected_stdout' in r:
        r['matched_expected']=r.get('stdout')==r['expected_stdout']
failures=[r for r in results if r['compile_exit'] or r.get('run_exit')!=0 or r.get('matched_expected') is False]
report={'compiler':subprocess.run(['clang++','--version'],capture_output=True,text=True).stdout,'node':subprocess.run(['node','--version'],capture_output=True,text=True).stdout.strip(),'loaded':loaded,'quizzes':quiz_records,'results':results,'failures':failures,'files':[{'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in file_paths]}
(REPORT/'native-checks.json').write_text(json.dumps(report,indent=2))
(REPORT/'files.txt').write_text('\n'.join(str(p.relative_to(ROOT)) for p in file_paths)+'\n')
print(json.dumps({'lessons':len(loaded),'quiz_questions':len(quiz_records),'compile_run_cases':len(results),'graded_cases':sum('expected' in r for r in results),'failures':failures},indent=2))
if failures: sys.exit(1)
