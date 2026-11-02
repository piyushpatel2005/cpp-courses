import sys,json
from pathlib import Path
sys.path.insert(0,'/Users/piyush.patel/IdeaProjects/intercourses/backend/src')
from app.content.loader import _load_lesson_dir,_load_module_quiz,_DEFAULT_CODE_EXTENSIONS
root=Path('/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming')
inv=json.loads((root/'.authoring/inventory.json').read_text())[12:16]
results=[]
for m in inv:
 for l in m['lessons']:
  p=root/m['directory']/l['directory']
  item=_load_lesson_dir(p,content_path=str((p/'lesson.md').relative_to(root)),course_slug='cpp-programming',module_slug=m['slug'],code_extensions=_DEFAULT_CODE_EXTENSIONS)
  assert item is not None
  assert item.lesson_type==l['type'] and item.slug==l['slug'] and item.sort_order==l['order']
  if l['type']=='coding':
   assert [f.path for f in item.code_files]==['main.cpp']
   assert [f.path for f in item.solution_code_files]==['main.cpp']
   assert item.test_code==(p/'test.js').read_text()
   assert item.code_files[0].content==(p/'main.cpp').read_text()
   assert item.solution_code_files[0].content==(p/'solution/main.cpp').read_text()
  else:assert not item.code_files and not item.test_code
  results.append({'slug':item.slug,'type':item.lesson_type,'sort_order':item.sort_order,'code_files':[f.path for f in item.code_files],'solution_files':[f.path for f in item.solution_code_files]})
 quiz=_load_module_quiz(root/m['directory'],'cpp');assert quiz and len(quiz.questions)==4
 for q in quiz.questions:assert q.correct in ['a','b','c'] and q.explanation
 results.append({'module':m['slug'],'quiz_questions':len(quiz.questions)})
(root/'.authoring/batch-13-16/backend-loader.json').write_text(json.dumps(results,indent=2)+'\n')
print('Backend loader: 29 lessons and 16 quiz questions verified; source/test/solution payloads match disk.')
