#!/usr/bin/env node
// Read-only application integration; all generated bundles/results live in scratch.
import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import crypto from 'node:crypto';
import {createRequire} from 'node:module';
import {spawnSync} from 'node:child_process';
const args = process.argv.slice(2);
const opt = (name, fallback) => {const i=args.indexOf('--'+name); return i<0?fallback:args[i+1];};
const app = path.resolve(opt('app','/Users/piyush.patel/IdeaProjects/intercourses'));
const scratch = path.resolve(opt('scratch','/Users/piyush.patel/.hermes/profiles/curriculum-dev/cache/scratch/cpp-course-build/runtime'));
const smoke = args.includes('--smoke');
const root = path.resolve(opt('content', smoke?path.join(scratch,'fixture-content'):'/Users/piyush.patel/IdeaProjects/cpp-courses'));
const slug = opt('course',smoke?'audit-fixture':'cpp-programming');
const out = path.resolve(opt('out',path.join(scratch,(smoke?'smoke-':'course-')+new Date().toISOString().replace(/[:.]/g,'-'))));
if(fs.existsSync(out)) throw Error('Refusing existing output directory: '+out);
fs.mkdirSync(out,{recursive:true});
const req=createRequire(path.join(app,'frontend/package.json'));
const esbuild=req('esbuild'), ts=req('typescript'), {chromium}=req('playwright');
const read=p=>fs.readFileSync(p,'utf8');
const sha=s=>crypto.createHash('sha256').update(s).digest('hex');
const save=(p,v)=>fs.writeFileSync(path.join(out,p),JSON.stringify(v,null,2)+'\n');
const write=(p,s)=>{fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,s);};
const walk=d=>fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.name.startsWith('.')||e.name==='node_modules'?[]:e.isDirectory()?walk(path.join(d,e.name)):[path.join(d,e.name)]).sort();
if(smoke){
 const c=path.join(root,slug), m=path.join(c,'01-basics'), l=path.join(m,'01-message'), i=path.join(m,'02-inline');
 write(path.join(c,'course.md'),'---\nslug: audit-fixture\ntitle: Audit fixture\nlanguage: cpp\nmodules:\n  - slug: basics\n    title: Basics\n    order: 1\n---\nScratch only.\n');
 write(path.join(l,'lesson.md'),'---\nslug: message\ntitle: Message\norder: 1\nlanguage: cpp\nruntime: pyodide\nlesson_type: coding\n---\n## Your Tasks\n\n1. Print done.\n\n```cpp\n#include <iostream>\nint main() { std::cout << "example\\n"; }\n```\n');
 write(path.join(l,'main.cpp'),'#include <iostream>\nint main() { std::cout << "pending\\n"; }\n');
 write(path.join(l,'solution/main.cpp'),'#include <iostream>\nint main() { std::cout << "done\\n"; }\n');
 write(path.join(l,'files.yaml'),'files:\n  - path: main.cpp\n');
 write(path.join(l,'test.js'),'test("Print done", () => { assert.equal(OUTPUT.trim(), "done"); });\n');
 write(path.join(i,'lesson.md'),'---\nslug: inline\ntitle: Inline\norder: 2\nlanguage: cpp\nruntime: pyodide\nlesson_type: interactive\n---\n```cpp run\n#include <iostream>\nint main() { std::cout << "inline\\n"; }\n```\n');
 write(path.join(i,'tests.yaml'),'blocks:\n  - index: 0\n    expected_output: inline\n');
 write(path.join(m,'quiz/index.yaml'),'title: Check\n');
 write(path.join(m,'quiz/q01.md'),'---\ntype: single_choice\noptions:\n  - id: a\n    text: "quiz"\n  - id: b\n    text: "other"\ncorrect: a\nexplanation: "The stream prints quiz."\n---\nWhat does this print?\n\n```cpp\n#include <iostream>\nint main() { std::cout << "quiz\\n"; }\n```\n');
}
const tracked = [path.join(app,'frontend/src/lib/clang-wasm-runner.ts'),path.join(app,'frontend/src/lib/runners/worker-host.ts'),path.join(app,'frontend/src/components/layout/LearnWorkspace.tsx'),path.join(app,'frontend/src/lib/content-loader.ts'),path.join(app,'backend/src/app/content/loader.py'),...walk(path.join(app,'frontend/public/wasm/cpp')),...walk(path.join(root,slug)),new URL(import.meta.url).pathname];
for(const p of [path.join(root,slug,'.authoring/inventory.json'),path.join(root,slug,'.authoring/contract.md'),opt('expectations',''),opt('plan','')])if(p&&fs.existsSync(p)&&!tracked.includes(path.resolve(p)))tracked.push(path.resolve(p));
const sourceHashes=Object.fromEntries(tracked.map(p=>[p,sha(fs.readFileSync(p))]));
save('source-hashes.json',sourceHashes);
// AST extraction preserves the entire production callback, including its assertion and error machinery.
const ws=read(path.join(app,'frontend/src/components/layout/LearnWorkspace.tsx'));
const tree=ts.createSourceFile('LearnWorkspace.tsx',ws,ts.ScriptTarget.Latest,true,ts.ScriptKind.TSX);
let callback;
function visit(n){if(ts.isVariableDeclaration(n)&&n.name.getText(tree)==='runPyodideClientTests') callback=n.initializer.arguments[0].getText(tree);ts.forEachChild(n,visit);}
visit(tree); if(!callback)throw Error('Production test callback not found');
write(path.join(out,'extracted-callback.ts'),callback);
const entry=`import {cppRunner} from ${JSON.stringify(path.join(app,'frontend/src/lib/clang-wasm-runner.ts'))};
globalThis.auditRun=async(job,timeout)=>{
 cppRunner.reset();
 let execution=null;
 const testCode=job.test_code||'',pytestCode='';
 const attemptGeneration={current:0};
 const codeRunner={getCancellationGeneration:()=>0,run:async source=>{execution=await cppRunner.run(source,timeout);return execution;}};
 const useEditorStore={getState:()=>({multiByLesson:{}})},lessonStorageKey='',preferredPath='main.cpp';
 const evaluate=${callback};
 try {const rows=testCode?await evaluate(job.code): (await codeRunner.run(job.code),[]);return {execution,rows};}
 catch(e){return {execution,rows:[],error:String(e)};}
 finally {cppRunner.reset();}
};`;
await esbuild.build({stdin:{contents:entry,loader:'ts',resolveDir:path.join(app,'frontend')},bundle:true,platform:'browser',format:'iife',outfile:path.join(out,'browser.js'),alias:{'@':path.join(app,'frontend/src')},define:{'process.env.NEXT_PUBLIC_WASM_BASE_URL':'""'}});
await esbuild.build({entryPoints:[path.join(app,'frontend/src/lib/content-loader.ts')],bundle:true,platform:'node',format:'cjs',outfile:path.join(out,'loader.cjs')});
process.env.CONTENT_DIR=root;
const loader=req(path.join(out,'loader.cjs'));
const course=loader.loadCourseDetail(slug);if(!course)throw Error('Course missing from frontend loader: '+slug);
const lessons=loader.listLessonParams().filter(p=>p.course===slug).map(p=>loader.loadLesson(p.course,p.module,p.lesson));
const quizzes=course.modules.map(m=>({module:m.slug,quiz:loader.loadModuleQuiz(slug,m.slug)}));
save('frontend.json',{course,lessons,quizzes});
const inventoryIssues=[];
const diskLessons=walk(path.join(root,slug)).filter(p=>path.basename(p)==='lesson.md');
if(diskLessons.length!==lessons.length)inventoryIssues.push(`Disk lessons ${diskLessons.length} != loader lessons ${lessons.length}`);
const planPath=opt('plan',smoke?'':path.join(root,slug,'.authoring/inventory.json'));
if(planPath){
 const plan=JSON.parse(read(planPath));
 const expected=plan.flatMap(m=>m.lessons.map(l=>`${m.slug}/${l.slug}:${l.type}:${l.order}`));
 const actual=lessons.map(l=>`${l.module_slug}/${l.slug}:${l.lesson_type}:${l.sort_order}`);
 if(JSON.stringify(expected)!==JSON.stringify(actual)) inventoryIssues.push('Frozen plan differs from ordered frontend lessons (see plan-check.json)');
 save('plan-check.json',{expected,actual});
 for(const m of plan){const q=quizzes.find(q=>q.module===m.slug)?.quiz;if(q?.questions.length!==4)inventoryIssues.push(`${m.slug}: expected four quiz questions, got ${q?.questions.length??0}`);}
}
// Backend parity uses the checked-out Python loader and installed environment, never a reimplementation.
const py=`import json,sys\nfrom pathlib import Path\nfrom app.content.loader import ContentLoader\nc=next(c for c in ContentLoader(Path(sys.argv[1])).load_courses() if c.slug==sys.argv[2])\nprint(c.model_dump_json())\n`;
write(path.join(out,'backend-export.py'),py);
const backend=spawnSync(opt('python',path.join(app,'backend/.venv/bin/python')),[path.join(out,'backend-export.py'),root,slug],{encoding:'utf8',env:{...process.env,PYTHONPATH:path.join(app,'backend/src'),PYTHONDONTWRITEBYTECODE:'1'},maxBuffer:32*1024*1024});
const parity={available:backend.status===0,issues:[]};
if(backend.status===0){
 const b=JSON.parse(backend.stdout);save('backend.json',b);
 const bl=b.modules.flatMap(m=>m.lessons);
 const fields=['content_path','course_slug','module_slug','slug','title','sort_order','language','lesson_type','runtime','default_code','expected_output','code_files','solution_code_files','test_code','pytest_code','interactive_tests','validation_rules','hints','body_markdown'];
 const stable=v=>Array.isArray(v)?v.map(stable):v&&typeof v==='object'?Object.fromEntries(Object.keys(v).sort().map(k=>[k,stable(v[k])])):v;
 for(const l of lessons){const r=bl.find(r=>r.module_slug===l.module_slug&&r.slug===l.slug);if(!r){parity.issues.push(l.slug+': backend missing');continue;}for(const f of fields){let a=l[f]??null,z=r[f]??null;if(f==='body_markdown'){a=a.trim();z=z.trim();}if(f==='code_files'||f==='solution_code_files'){const files=v=>v.map(x=>({...x,readonly:x.readonly??false,hidden:x.hidden??false}));a=files(a);z=files(z);}if(JSON.stringify(stable(a))!==JSON.stringify(stable(z)))parity.issues.push(`${l.module_slug}/${l.slug}: ${f}`);}}
 if(bl.length!==lessons.length)parity.issues.push('Lesson count mismatch');
 for(const q of quizzes){const bq=b.modules.find(m=>m.slug===q.module)?.quiz??null;if(JSON.stringify(stable(q.quiz))!==JSON.stringify(stable(bq)))parity.issues.push(q.module+': quiz mismatch');}
}else {parity.issues.push(backend.stderr||backend.error?.message||'backend export failed');}
save('parity.json',parity);
if(parity.issues.length)inventoryIssues.push('Backend parity failed/unavailable');
const jobs=[],skipped=[];
const overrides=opt('expectations','')?JSON.parse(read(opt('expectations'))):{};
function add(j){if(smoke&&j.kind==='example')j.expected_output='example';if(smoke&&j.kind==='quiz-example')j.expected_output='quiz';Object.assign(j,overrides[j.id]||{});if(j.skip_reason){skipped.push(j);return;}j.code_hash=sha(j.code);j.test_hash=sha(j.test_code||'');j.job_hash=sha(JSON.stringify(j));jobs.push(j);}
function testNames(code){const t=ts.createSourceFile('test.js',code,ts.ScriptTarget.Latest,true,ts.ScriptKind.JS);return t.statements.filter(s=>ts.isExpressionStatement(s)&&ts.isCallExpression(s.expression)&&s.expression.expression.getText(t)==='test').map(s=>{const n=s.expression.arguments[0];if(!n||!ts.isStringLiteralLike(n))throw Error('Tests must have literal names');return n.text;});}
function fences(body,base,expectations=[],quiz=null){let n=0,run=0;for(const f of body.matchAll(/^```([^\n]*)\n([\s\S]*?)^```\s*$/gm)){
 const info=f[1].trim().split(/\s+/),isRun=info.includes('run'),r=isRun?run++:null;
 if(!['cpp','c++','cxx'].includes(info[0]))continue;
 const id=`${base}/${isRun?'run':'example'}-${n++}`,code=f[2];
 if(!isRun&&!/\bint\s+main\s*\(/.test(code)){skipped.push({id,code,reason:'fragment: no complete int main; not executed'});continue;}
 if(!isRun&&/\b(?:cin|throw|try|catch|random_device|sleep_for|system)\b|\bwhile\s*\(\s*(true|1)\s*\)/.test(code)){skipped.push({id,code,reason:'needs explicit safety review; not automatically executed'});continue;}
 const expected=expectations.find(e=>e.index===r)?.expected_output;
 if(isRun&&expected===undefined)inventoryIssues.push(id+': missing tests.yaml expectation');
 add({id,kind:isRun?'runnable':quiz?'quiz-example':'example',code,expected_output:expected,quiz,output_check:expected===undefined?'runtime-only; semantic expectation not supplied':'exact-trimmed'});
 }}
for(const l of lessons){
 const base=`${l.module_slug}/${l.slug}`;
 if(l.lesson_type==='coding'){
  const names=testNames(l.test_code||'');
  const tasks=(l.body_markdown.match(/^## (?:Your Tasks?|Exercises?)\s*\n([\s\S]*?)(?=^## |$(?![\s\S]))/m)?.[1]||'').match(/^\s*\d+[.)]\s+/gm)||[];
  if(!names.length||names.length!==tasks.length)inventoryIssues.push(`${base}: ${tasks.length} tasks vs ${names.length} literal top-level tests`);
  if(l.runtime!=='pyodide'||l.language!=='cpp')inventoryIssues.push(base+': unexpected dispatch');
  if(l.code_files.length!==1||l.code_files[0]?.path!=='main.cpp')inventoryIssues.push(base+': expected one main.cpp starter');
  const reference=l.solution_code_files.find(f=>f.path==='main.cpp');
  if(!reference)inventoryIssues.push(base+': reference missing');
  for(const kind of ['starter','solution'])add({id:base+'/'+kind,kind,code:kind==='starter'?(l.code_files.find(f=>f.path==='main.cpp')?.content||l.default_code):(reference?.content||''),test_code:l.test_code||'',expected_names:names,expected_vector:names.map(()=>kind==='solution'),lesson_hash:sha(JSON.stringify(l))});
 }
 fences(l.body_markdown,base,l.interactive_tests);
}
for(const q of quizzes)for(const question of q.quiz?.questions||[])fences(question.body_markdown,`${q.module}/quiz/${question.id}`,[],question);
add({id:'probe/compiler-default',kind:'probe',code:'#include <iostream>\nint main(){std::cout << __clang_version__ << "\\n" << __cplusplus << "\\n";}\n',output_check:'compiler version and default dialect observation'});
if(new Set(jobs.map(j=>j.id)).size!==jobs.length)throw Error('Duplicate job IDs');
save('inventory.json',{root,slug,courseModules:course.modules.length,lessons:lessons.length,quizQuestions:quizzes.reduce((n,q)=>n+(q.quiz?.questions.length||0),0),jobs,skipped,inventoryIssues});
if(args.includes('--inventory-only')){console.log(JSON.stringify({out,jobs:jobs.length,inventoryIssues,parity},null,2));process.exit(inventoryIssues.length?1:0);}
let selected=jobs;
if(opt('select','')){const re=new RegExp(opt('select'));selected=selected.filter(j=>re.test(j.id));}
if(opt('failed-from','')){const rows=read(opt('failed-from')).trim().split('\n').filter(Boolean).map(JSON.parse);const ids=new Set(rows.filter(r=>!r.accepted).map(r=>r.id));selected=selected.filter(j=>ids.has(j.id));}
if(!selected.length)throw Error('No selected jobs');
save('selected.json',selected.map(j=>j.id));
const server=http.createServer((request,response)=>{
 const url=new URL(request.url,'http://localhost');
 let file;
 if(url.pathname==='/') {response.setHeader('Content-Type','text/html');response.end('<!doctype html><title>C++ runtime audit</title><script src="/browser.js"></script>');return;}
 if(url.pathname==='/browser.js')file=path.join(out,'browser.js');
 else if(/^\/wasm\/cpp\/[^/]+$/.test(url.pathname))file=path.join(app,'frontend/public',url.pathname);
 if(!file||!fs.existsSync(file)){response.writeHead(404);response.end();return;}
 response.setHeader('Content-Type',file.endsWith('.js')?'text/javascript':'application/octet-stream');fs.createReadStream(file).pipe(response);
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
let browser;const resultPath=path.join(out,'results.jsonl');fs.writeFileSync(resultPath,'');
try{
 const launch={headless:true};if(opt('channel',''))launch.channel=opt('channel');
 try{browser=await chromium.launch(launch);}catch(e){if(launch.channel)throw e;browser=await chromium.launch({...launch,channel:'chrome'});}
 save('browser.json',{version:browser.version(),localAssets:true});
 const page=await browser.newPage();await page.goto(`http://127.0.0.1:${server.address().port}/`);await page.waitForFunction(()=>typeof auditRun==='function');
 for(const j of selected){
  const start=Date.now();let result;
  try{result=await page.evaluate(async({j,timeout})=>await globalThis.auditRun(j,timeout),{j,timeout:Number(opt('timeout','30000'))});}catch(e){result={error:String(e)};}
  const e=result.execution;const reasons=[];
  if(result.error)reasons.push(result.error);
  if(!e||e.exit_code!==0)reasons.push('Execution did not exit zero');
  if(e?.stderr)reasons.push('Nonempty stderr');
  if(/(?:^|\n)(?:[^\n]*:\d+:\d+:\s*(?:warning|error|note):|(?:clang|wasm-ld|lld):\s*(?:warning|error):)|\b\d+ warnings? generated\./i.test(e?.stdout||''))reasons.push('Compiler diagnostics in stdout');
  if(j.expected_names&&JSON.stringify(result.rows?.map(r=>r.name))!==JSON.stringify(j.expected_names))reasons.push('Test names/count mismatch');
  if(j.expected_vector&&JSON.stringify(result.rows?.map(r=>r.passed))!==JSON.stringify(j.expected_vector))reasons.push('Test result vector mismatch');
  if(j.expected_output!==undefined&&(e?.stdout||'').trim()!==String(j.expected_output).trim())reasons.push('Output mismatch');
  const row={id:j.id,kind:j.kind,job_hash:j.job_hash,code_hash:j.code_hash,test_hash:j.test_hash,expected_names:j.expected_names,expected_vector:j.expected_vector,expected_output:j.expected_output,output_check:j.output_check,...result,accepted:reasons.length===0,reasons,elapsed_ms:Date.now()-start};
  fs.appendFileSync(resultPath,JSON.stringify(row)+'\n');console.log(`${row.accepted?'OK':'FAIL'} ${j.id} ${row.elapsed_ms}ms ${reasons.join('; ')}`);
 }
}finally{if(browser)await browser.close();await new Promise(r=>server.close(r));}
const rows=read(resultPath).trim().split('\n').filter(Boolean).map(JSON.parse);
const drift=[...tracked.filter(p=>!fs.existsSync(p)||sha(fs.readFileSync(p))!==sourceHashes[p]),...walk(path.join(root,slug)).filter(p=>!(p in sourceHashes))];
const summary={out,selected:selected.length,recorded:rows.length,accepted:rows.filter(r=>r.accepted).length,failed:rows.filter(r=>!r.accepted).map(r=>r.id),inventoryIssues,drift,parity,partialSelection:selected.length!==jobs.length,runtimeOnly:rows.filter(r=>r.expected_output===undefined&&!r.expected_vector&&r.kind!=='probe').map(r=>r.id),skipped:skipped.length,compilerProbe:rows.find(r=>r.id==='probe/compiler-default')?.execution,scope:'Actual production cppRunner + full OUTPUT callback in real Chromium. Not application editor, navigation, rendered prose, or quiz UI acceptance.'};
summary.fullOutputCoverage=summary.runtimeOnly.length===0;
summary.acceptedAudit=rows.length===selected.length&&new Set(rows.map(r=>r.id)).size===selected.length&&!summary.failed.length&&!inventoryIssues.length&&!drift.length;
summary.completeCourseRuntimeAudit=summary.acceptedAudit&&!summary.partialSelection;
summary.completeCourseOutputAudit=summary.completeCourseRuntimeAudit&&summary.fullOutputCoverage;
save('summary.json',summary);console.log(JSON.stringify(summary,null,2));process.exitCode=summary.acceptedAudit?0:1;
