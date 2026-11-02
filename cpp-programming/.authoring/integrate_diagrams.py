"""Integrate reviewed figures only after all module authors have finished."""
from pathlib import Path
import json, hashlib
ROOT = Path(__file__).resolve().parents[1]
rows = json.loads((ROOT / '.authoring/diagram-map.json').read_text())
report = json.loads((ROOT / '.authoring/diagram-report.json').read_text())
for record in report['records']:
    for entry in record['files'].values():
        path = Path(entry['path'])
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256'], path
captions = {
'read-a-program': 'The browser handles compilation when you run `main.cpp`. In this small program, execution reaches the output statement and displays `Ready`.',
'choose-with-if': 'Here, `seats` is 3. The condition is true, so the program prints `Space` before continuing. With no seats, it would skip that statement.',
'what-is-a-loop': 'Follow the counter through two turns. It starts at 0, prints 0, increases to 1, prints 1, and increases to 2. The next check is false. The notation `++i` means “add one to i.”',
'pass-arguments': 'This example calls `add(4, 7)`. The function receives copies in its `int` parameters and returns 11 to its caller.',
'fixed-size-arrays': 'This array has four elements but no element at index 4. The notation `[0, 4)` includes 0 and stops before 4.',
'tables-of-values': 'The first index chooses the row and the second chooses the column. In this separate table, `table[1][2]` selects 12.',
'another-name-for-a-value': 'Both names identify the same `int` object. Assigning 9 through `alias` changes the value read through `count`; it does not rebind the reference.',
'point-to-an-object': 'Unlike the reference above, `p` is a separate object storing an address. Writing through `*p` changes `score` while leaving that address in `p` unchanged.',
'respect-object-lifetimes': 'The pointer outlives the object in the inner block. Its old address must not be used to read or write that object after the closing brace.',
'protect-an-invariant': 'This separate counter example accepts an addition only when the count will remain between 0 and 100. The public operation checks the request before changing private state.',
'transfer-ownership': 'The two arrows describe different times, not shared ownership. After the move, `a` is empty and `b` owns the same allocated integer.',
'understand-iterators': 'The range includes the first element and excludes `end()`. The orange box is an end marker, not a fourth value.',
'capture-a-value': 'The lambda stores its own copy of 3 when it is created. Changing the outside `limit` to 8 afterward does not change that captured value.',
'write-a-function-template': 'For this small `twice` template, an `int` call and a `double` call use the same written expression with different concrete types.',
'follow-recursion': 'This trace uses a separate `sum` function with a nonnegative argument of 2. Each call waits for the next result; the base case returns 0, then the waiting calls return 1 and 3.',
'override-a-virtual-function': 'In this call-flow example, the expression uses an `Animal` reference, but the actual object is a `Dog`. Because `sound` is virtual, the call selects the `Dog` override.'
}
assert len(rows) == len(captions) == 16
changes=[]
for row in rows:
    path=ROOT / row['lesson']
    text=path.read_text()
    if '](' + row['svg'] + ')' in text:
        continue
    # Keep markup-like C++ type spellings out of plain text captions.
    alt=row['alt'].split('. Illustrative example',1)[0] + '.'
    block='\n\n!['+alt+']('+row['svg']+')\n\n'+captions[row['slug']]+'\n\n'
    if '\n## Your Tasks' in text:
        text=text.replace('\n## Your Tasks',block+'## Your Tasks',1)
    else:
        text=text.rstrip()+block
    path.write_text(text)
    changes.append(str(path.relative_to(ROOT)))
print(json.dumps({'integrated':len(changes),'lessons':changes},indent=2))
