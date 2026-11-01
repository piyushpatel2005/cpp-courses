from pathlib import Path
import json, subprocess, concurrent.futures, re, hashlib, sys
import yaml
ROOT=Path('/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming')
REPORT=ROOT/'.authoring/batch-13-16'
SCRATCH=Path('/Users/piyush.patel/.hermes/profiles/curriculum-dev/cache/scratch/batch-13-16-native');SCRATCH.mkdir(exist_ok=True)
inv=json.loads((ROOT/'.authoring/inventory.json').read_text())[12:16]
partials={r['path']:r for r in json.loads((REPORT/'partials.json').read_text())}
job=[]; metadata=[]
for m in inv:
 for l in m['lessons']:
  p=ROOT/m['directory']/l['directory']; rel=str(p.relative_to(ROOT)); text=(p/'lesson.md').read_text(); fm=yaml.safe_load(text.split('---',2)[1])
  assert fm['slug']==l['slug'] and fm['order']==l['order'] and fm['lesson_type']==l['type']
  assert all(fm.get(k) for k in ['summary','seo_title','seo_description','seo_keywords'])
  assert not re.search(r'```cpp\s+run',text)
  if l['type']=='coding':
   assert yaml.safe_load((p/'files.yaml').read_text())=={'files':[{'path':'main.cpp'}]}
   tests=(p/'test.js').read_text(); count=len(re.findall(r'^test\(',tests,re.M)); tasks=len(re.findall(r'^\d+\. ',text.split('## Your Tasks')[1],re.M)); assert count==tasks
   for kind,code in [('starter',(p/'main.cpp').read_text()),('partial',partials[rel]['partial']),('solution',(p/'solution/main.cpp').read_text())]:
    job.append({'lesson':rel,'kind':kind,'code':code,'tests':tests,'count':count})
  else:
   assert not (p/'main.cpp').exists() and '## Your Tasks' not in text
  for i,code in enumerate(re.findall(r'```cpp\n(.*?)```',text,re.S)):
   job.append({'lesson':rel,'kind':'example'+str(i),'code':code})
  metadata.append({'path':rel,'type':l['type'],'prose_words':len(re.sub(r'```.*?```','',text,flags=re.S).split())})
 quiz=ROOT/m['directory']/'quiz';qs=sorted(quiz.glob('q*.md'));assert len(qs)==4
 for q in qs:
  text=q.read_text();fm=yaml.safe_load(text.split('---',2)[1]);assert fm['type']=='single_choice' and [o['id'] for o in fm['options']]==list('abc') and fm['correct'] in 'abc' and isinstance(fm['explanation'],str)
  for i,code in enumerate(re.findall(r'```cpp\n(.*?)```',text,re.S)):
   job.append({'lesson':str(q.relative_to(ROOT)),'kind':'quiz'+str(i),'code':code})
def run(j):
 key=hashlib.sha256((j['lesson']+j['kind']).encode()).hexdigest()[:14];src=SCRATCH/(key+'.cpp');exe=SCRATCH/key;src.write_text(j['code'])
 compile=subprocess.run(['clang++','-std=c++14','-pedantic-errors',str(src),'-o',str(exe)],capture_output=True,text=True,timeout=45)
 result={k:v for k,v in j.items() if k not in ['code','tests']};result['compile_exit']=compile.returncode;result['compile_stderr']=compile.stderr;result['source_sha256']=hashlib.sha256(j['code'].encode()).hexdigest()
 if compile.returncode: return result
 out=subprocess.run([str(exe)],capture_output=True,text=True,timeout=5);result.update(exit=out.returncode,stdout=out.stdout,stderr=out.stderr)
 if 'tests' in j:
  checked=subprocess.run(['node',str(REPORT/'output-check.cjs')],input=json.dumps({'output':out.stdout+out.stderr,'tests':j['tests']}),capture_output=True,text=True,timeout=10)
  assert checked.returncode==0,checked.stderr
  result['tests']=json.loads(checked.stdout);result['vector']=[t['pass'] for t in result['tests']]
  expected={'starter':[False]*j['count'],'partial':[True]+[False]*(j['count']-1),'solution':[True]*j['count']}[j['kind']]
  result['expected']=expected;result['accepted']=result['vector']==expected
 return result
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:results=list(pool.map(run,job))
(REPORT/'native-results.json').write_text(json.dumps(results,indent=2)+'\n')
(REPORT/'metadata-audit.json').write_text(json.dumps(metadata,indent=2)+'\n')
errors=[r for r in results if r['compile_exit']!=0 or r.get('exit')!=0 or r.get('accepted') is False]
print(json.dumps({'programs':len(results),'coding':len(partials),'quiz_questions':16,'errors':errors},indent=2))
# Verify that every later project starter retains all completed definitions and the prior main body.
continuity=[]
project=inv[-1]
for a,b in zip(project['lessons'][:4],project['lessons'][1:5]):
 prior=(ROOT/project['directory']/a['directory']/'solution/main.cpp').read_text();nxt=(ROOT/project['directory']/b['directory']/'main.cpp').read_text()
 olddefs,oldmain=prior.split('int main() {\n');newdefs,newmain=nxt.split('int main() {\n')
 same=newdefs.startswith(olddefs.rstrip()+'\n') and newmain.startswith(oldmain.rsplit('}',1)[0])
 continuity.append({'from':a['slug'],'to':b['slug'],'all_completed_definitions_and_main_prefix_retained':same});assert same,(a['slug'],b['slug'])
(REPORT/'project-continuity.json').write_text(json.dumps(continuity,indent=2)+'\n')
assert not errors
