from build import ROOT, INVENTORY, RECORDS, add, program
import json

add('compare-values', 'Compare Values', 'Use comparison operators to produce true-or-false answers from numbers.', r'''
A program can calculate whether a room is full, not just how many people are in it. A **comparison** relates two values and produces a `bool`: either `true` or `false`.

| Operator | Question |
| --- | --- |
| `==` | Are the values equal? |
| `!=` | Are they different? |
| `<` | Is the left value smaller? |
| `>` | Is the left value larger? |
| `<=` | Is the left value smaller or equal? |
| `>=` | Is the left value larger or equal? |

```cpp
#include <iostream>

int main() {
    int visitors = 7;
    int capacity = 10;
    bool full = visitors == capacity;
    bool space = visitors < capacity;
    std::cout << std::boolalpha;
    std::cout << full << "\n";
    std::cout << space << "\n";
    return 0;
}
```

This prints `false` and then `true`. The comparison reads the numbers without changing them. Notice that `==` has two equals signs. A single `=` performs assignment; it does not ask an equality question.

The boundary is important. If a rule says “at least ten,” use `>=`, which includes exactly ten. If it says “more than ten,” use `>`, which excludes ten. Read a condition aloud to check which rule you meant.

The starter has `18` bookings and a capacity of `20`. Replace the two boolean placeholders with comparisons using those names. The output is already configured with `std::boolalpha`, so you can read the answers as words. Both results describe the same booking data; neither should modify it.
''', 'int bookings = 18;\nint capacity = 20;\nbool hasSpace = false;\nbool full = true;\nstd::cout << std::boolalpha;\nstd::cout << "Has space: " << hasSpace << "\\n";\nstd::cout << "Full: " << full << "\\n";', [('bool hasSpace = false;', 'bool hasSpace = bookings < capacity;'), ('bool full = true;', 'bool full = bookings == capacity;')], ['Initialize `hasSpace` with a comparison asking whether `bookings` is less than `capacity`. Expect `Has space: true`.', 'Initialize `full` with an equality comparison between `bookings` and `capacity`. Expect `Full: false`.'], ['Has space: true', 'Full: false'])

add('combine-conditions', 'Combine Conditions', 'Combine boolean facts with logical AND, OR, and NOT.', r'''
An event rule may depend on more than one fact. A guest might need both a booking and a badge. Another rule might accept either a booking or a walk-in pass. **Logical operators** combine boolean answers.

| Operator | Read as | True when |
| --- | --- | --- |
| `&&` | AND | Both sides are true |
| `||` | OR | At least one side is true |
| `!` | NOT | The following condition is false |

```cpp
#include <iostream>

int main() {
    bool booked = true;
    bool hasBadge = false;
    bool admitted = booked && hasBadge;
    bool needsBadge = !hasBadge;
    std::cout << std::boolalpha;
    std::cout << admitted << "\n";
    std::cout << needsBadge << "\n";
    return 0;
}
```

This prints `false` and `true`. The first result needs two true facts, but `hasBadge` is false. The second reverses that false value. NOT creates an opposite answer; it does not change the stored `hasBadge` value.

C++'s OR includes the situation where both sides are true. It does not mean “exactly one.” Write two vertical bars for `||` and two ampersands for `&&`; the single-character operators have different purposes.

You can combine comparisons too, such as `(age >= 12) && (age <= 17)`. Parentheses around each comparison make the two questions easy to see. For `&&`, C++ skips the right side when the left is false; for `||`, it skips the right side when the left is true. This is called short-circuit evaluation.

Your starter supplies three boolean facts. Use those names to form the requested answers rather than replacing the results with the words you expect to see.
''', 'bool registered = true;\nbool hasBadge = true;\nbool walkIn = false;\nbool ready = false;\nbool eligible = false;\nbool needsRegistration = true;\nstd::cout << std::boolalpha;\nstd::cout << "Ready: " << ready << "\\n";\nstd::cout << "Eligible: " << eligible << "\\n";\nstd::cout << "Needs registration: " << needsRegistration << "\\n";', [('bool ready = false;', 'bool ready = registered && hasBadge;'), ('bool eligible = false;', 'bool eligible = registered || walkIn;'), ('bool needsRegistration = true;', 'bool needsRegistration = !registered;')], ['Initialize `ready` with `registered && hasBadge`. Expect `Ready: true`.', 'Initialize `eligible` using OR between `registered` and `walkIn`. Expect `Eligible: true`.', 'Initialize `needsRegistration` using NOT on `registered`. Expect `Needs registration: false`.'], ['Ready: true','Eligible: true','Needs registration: false'])

add('choose-with-if', 'Choose with if', 'Execute a statement only when an if condition is true.', r'''
A comparison gives a true-or-false answer. An **if statement** uses that answer to decide whether a block of instructions should run.

```cpp
#include <iostream>
#include <string>

int main() {
    int available = 4;
    std::string notice = "No places";
    if (available > 0) {
        notice = "Booking available";
    }
    std::cout << notice << "\n";
    return 0;
}
```

The condition goes inside parentheses after `if`. C++ evaluates it when execution reaches that statement. When it is true, the instructions inside the braces run. When it is false, execution skips that block and continues afterward.

Here the condition is true, so the assignment replaces `notice` with `"Booking available"`. If `available` were zero, the initial notice would remain. In either case, the output statement after the closing brace runs. That statement is outside the conditional block.

Use braces even for one instruction. They show which work belongs to the decision and make later additions less error-prone. Do not put a semicolon immediately after `if (...)`; the opening brace should follow the condition. The assignment inside the block does end with a semicolon.

Your program checks whether the chair count needs attention. The supplied count is `8`, and fewer than `10` chairs means the notice should become `"Bring more chairs"`. Keep the initial fallback notice and the output statement. Add only the conditional block at the comment, assigning to the existing `notice` rather than declaring a new string inside the braces.
''', 'int chairs = 8;\nstd::string notice = "Enough chairs";\n// Add the conditional update here.\nstd::cout << notice << "\\n";', [('// Add the conditional update here.', 'if (chairs < 10) {\n        notice = "Bring more chairs";\n    }')], ['Add an `if` block that assigns `"Bring more chairs"` to `notice` when `chairs < 10`. The supplied output should print that notice.'], ['Bring more chairs'], ['string'])

add('choose-an-alternative', 'Choose an Alternative', 'Use if and else to choose exactly one of two outcomes.', r'''
A room check has two useful outcomes: available or full. An `if` statement can handle the first condition; an **else** block supplies the alternative when that condition is false.

```cpp
#include <iostream>
#include <string>

int main() {
    int visitors = 6;
    int limit = 9;
    std::string status = "Pending";
    if (visitors < limit) {
        status = "Available";
    } else {
        status = "Full";
    }
    std::cout << status << "\n";
    return 0;
}
```

Only one branch runs. `else` does not need its own condition: it means “otherwise” for the preceding `if`. Once the chosen block finishes, execution continues after the entire decision.

This differs from writing two independent `if` statements. Two independent conditions are both checked and might both be true. An `if`/`else` pair expresses mutually exclusive alternatives directly.

Pay attention to equality at the boundary. With `visitors < limit`, exactly reaching the limit belongs in the `else` branch. A room with no remaining capacity should not still report available. Reading the condition together with its alternative helps catch this kind of mistake.

In your starter, `booked` and `capacity` are both `12`. The result string is a temporary `"Pending"`. Replace the comment with a complete decision: select `"Places available"` below capacity and `"Fully booked"` otherwise. The output line is already present after the decision, so both paths use the same display code.
''', 'int booked = 12;\nint capacity = 12;\nstd::string status = "Pending";\n// Choose the booking status here.\nstd::cout << status << "\\n";', [('// Choose the booking status here.', 'if (booked < capacity) {\n        status = "Places available";\n    } else {\n        status = "Fully booked";\n    }')], ['Use an `if`/`else` block to assign `"Places available"` to `status` when `booked < capacity`, or `"Fully booked"` otherwise. For the supplied values, expect `Fully booked`.'], ['Fully booked'], ['string'])

add('choose-between-ranges', 'Choose Between Ranges', 'Order an if, else if, and else chain to select one numeric range.', r'''
Two alternatives are not always enough. A session may be short, standard, or extended depending on its duration. Use **else if** to ask another question only when an earlier condition was false.

```cpp
#include <iostream>
#include <string>

int main() {
    int minutes = 50;
    std::string length = "Pending";
    if (minutes < 30) {
        length = "Short";
    } else if (minutes < 90) {
        length = "Standard";
    } else {
        length = "Extended";
    }
    std::cout << length << "\n";
    return 0;
}
```

This prints `Standard`. The first test fails. The second succeeds, so its block runs and the rest of the chain is skipped. At most one block in this chain runs.

The second condition does not repeat `minutes >= 30`. Reaching it already tells us the first condition was false. Together, the earlier failure and the new test define the middle range. The final `else` covers everything left over.

Order the thresholds carefully. If you checked `minutes < 90` first, a ten-minute session would enter that branch and never reach a later short-session test. Start with the lowest upper boundary when building these increasing ranges.

Your task sorts a nonnegative age into an event category: below `13` is `"Child"`, from `13` through `17` is `"Teen"`, and `18` or above is `"Adult"`. Use `< 13`, then `< 18`, then a final `else`. The supplied age is exactly `13`, so this checks the start of the middle range rather than an easy value far from a boundary.
''', 'int age = 13;\nstd::string category = "Pending";\n// Select the age category here.\nstd::cout << "Category: " << category << "\\n";', [('// Select the age category here.', 'if (age < 13) {\n        category = "Child";\n    } else if (age < 18) {\n        category = "Teen";\n    } else {\n        category = "Adult";\n    }')], ['Write an `if`/`else if`/`else` chain assigning `category` to `"Child"` below 13, `"Teen"` below 18 after that, or `"Adult"` otherwise. The supplied age should produce `Category: Teen`.'], ['Category: Teen'], ['string'])

add('select-with-switch', 'Select with switch', 'Add an integer case to a switch and stop it with break.', r'''
When a decision matches one integer or character against several exact values, a **switch statement** can make the alternatives easy to scan. It is a selection tool, not a replacement for every range comparison.

```cpp
#include <iostream>
#include <string>

int main() {
    int roomCode = 3;
    std::string room = "Pending";
    switch (roomCode) {
        case 1:
            room = "Kitchen";
            break;
        case 3:
            room = "Studio";
            break;
        default:
            room = "Reception";
            break;
    }
    std::cout << room << "\n";
    return 0;
}
```

`switch (roomCode)` evaluates the selection value. A `case` label names an exact value followed by a colon. Here execution begins at `case 3`, assigns `"Studio"`, and reaches `break`. The `break` exits the switch so execution continues at the output statement.

Without that `break`, execution can continue into the following case or default statements. This is called fallthrough. For these independent choices, each branch should stop after setting its result. The `default` label provides a fallback when no case matches; it does not need a comparison.

Use `if` chains for ranges such as “less than eighteen.” Use this form of `switch` for discrete integer or character choices; a `std::string` is not a supported switch condition.

The starter selects event session code `2`. It already handles code `1` and unknown codes. Add the missing `case 2` before `default`, assigning `"Craft table"` to `session` and then breaking. If you forget the break, the fallback will overwrite your selection, which you can see in the Console.
''', 'int sessionCode = 2;\nstd::string session = "Pending";\nswitch (sessionCode) {\n    case 1:\n        session = "Welcome desk";\n        break;\n    // Add case 2 here.\n    default:\n        session = "Ask a volunteer";\n        break;\n}\nstd::cout << "Session: " << session << "\\n";', [('// Add case 2 here.', 'case 2:\n            session = "Craft table";\n            break;')], ['Add `case 2` to assign `"Craft table"` to `session`, ending that case with `break;`. Expect `Session: Craft table`.'], ['Session: Craft table'], ['string'])

add('pick-a-short-result', 'Pick a Short Result', 'Use the conditional operator to choose one of two values in an expression.', r'''
An `if`/`else` statement is useful for blocks of work. When a decision only chooses between two short values, the **conditional operator** can express that choice inside an initializer.

Its shape is `condition ? valueWhenTrue : valueWhenFalse`. The question mark separates the condition from the first value, and the colon introduces the alternative.

```cpp
#include <iostream>
#include <string>

int main() {
    bool quietSession = true;
    std::string sign = quietSession ? "Quiet room" : "Conversation room";
    std::cout << sign << "\n";
    return 0;
}
```

The condition is true, so this prints `Quiet room`. If it were false, the initializer would use `"Conversation room"`. Only the selected alternative is evaluated. The conditional operator produces a value; the declaration then uses that value to initialize `sign`.

The name *ternary operator* refers to its three parts: a condition and two alternatives. You do not need a separate `if` block or braces for this expression. You still need the semicolon that ends the declaration.

Keep this form short. A chain of nested question marks is difficult to read, and several assignments or actions belong more naturally in an `if`/`else` block. Choose the notation that makes the decision clearer rather than the notation with the fewest characters.

Your starter supplies `hasBooking = false`. Use it to choose a desk label: a booked visitor goes to `"Check-in desk"`; a visitor without a booking goes to `"Registration desk"`. Replace the string initializer, leaving the labeled output statement unchanged.
''', 'bool hasBooking = false;\nstd::string desk = "Pending";\nstd::cout << "Go to: " << desk << "\\n";', [('std::string desk = "Pending";', 'std::string desk = hasBooking ? "Check-in desk" : "Registration desk";')], ['Initialize `desk` with the conditional operator, selecting `"Check-in desk"` when `hasBooking` is true and `"Registration desk"` otherwise. Expect `Go to: Registration desk`.'], ['Go to: Registration desk'], ['string'])

add('price-a-ticket', 'Price a Ticket', 'Combine a price bracket, a member discount, and integer-cent arithmetic.', r'''
Build a ticket quote for a community event. The base price depends on age, and membership determines a separate discount. Keeping these decisions separate makes the price rule easier to check.

Use these event rules:

| Visitor | Base price |
| --- | --- |
| Under 18 | 600 cents |
| 18 or older | 1000 cents |

Members receive a `100`-cent discount. Non-members receive no discount. The supplied visitor is `16` years old and is a member. These are fixed facts in this small program; there is no keyboard input to collect.

First choose the base price with `if`/`else`. Next choose the discount with the conditional operator. Finally subtract the discount from the base. You do not need nested decisions: the age decision and membership decision answer different questions.

The starter includes one output line for each result. These are useful checkpoints, not extra statements you need to write. All monetary calculations stay in integer cents. The final line converts to dollars and uses the two-decimal formatting from the preceding section.

The zero initializers keep the unfinished program safe to run. They are not valid completed answers. After the first task, only the base-price check should pass; after the second, the discount should also be correct. The final calculation connects the two completed pieces into the displayed ticket price.
''', 'int age = 16;\nbool member = true;\nint baseCents = 0;\n// Choose the base price here.\nint discountCents = 0;\nint finalCents = 0;\nstd::cout << "Base cents: " << baseCents << "\\n";\nstd::cout << "Discount cents: " << discountCents << "\\n";\nstd::cout << std::fixed << std::setprecision(2);\nstd::cout << "Ticket: $" << static_cast<double>(finalCents) / 100 << "\\n";', [('// Choose the base price here.', 'if (age < 18) {\n        baseCents = 600;\n    } else {\n        baseCents = 1000;\n    }'), ('int discountCents = 0;', 'int discountCents = member ? 100 : 0;'), ('int finalCents = 0;', 'int finalCents = baseCents - discountCents;')], ['At the comment, use `if`/`else` to assign `baseCents`: 600 when `age < 18`, or 1000 otherwise. Expect `Base cents: 600`.', 'Initialize `discountCents` with `member ? 100 : 0`. Expect `Discount cents: 100`.', 'Initialize `finalCents` by subtracting `discountCents` from `baseCents`. Expect `Ticket: $5.00`.'], ['Base cents: 600','Discount cents: 100','Ticket: $5.00'], ['iomanip'])

QUIZZES = [
    [
        ('What appears in the Console when this complete program runs?\n\n```cpp\n' + program('std::cout << "Welcome" << "\\n";') + '```', ['Welcome', '"Welcome"', 'std::cout'], 'a', 'The quotes delimit the text literal; the output contains the text, not its C++ notation.'),
        ('What is the purpose of `#include <iostream>` in the programs from this section?', ['It prints the program title.', 'It makes standard input/output declarations available, including std::cout.', 'It ends the main function.'], 'b', 'The header supplies declarations used by output code; including it does not itself print anything.'),
        ('What value is printed?\n\n```cpp\n' + program('int chairs = 4;\nchairs = 9;\nstd::cout << chairs << "\\n";') + '```', ['4', 'chairs', '9'], 'c', 'The assignment replaces the initial value before the output statement reads chairs.'),
        ('Which statement about this program is correct?\n\n```cpp\n' + program('// A note for volunteers\nstd::cout << "Open" << "\\n";') + '```', ['The note appears before Open in the Console.', 'Only Open is printed; the comment is ignored.', 'return 0 prints an extra zero.'], 'b', 'A line comment is for source readers. return 0 reports successful completion rather than writing output.'),
    ],
    [
        ('Which declaration is the best match for a room name containing several words?', ["char room = 'A';", 'int room = 12;', 'std::string room = "North meeting room";'], 'c', 'std::string stores text; char is for one character and int is for whole-number values.'),
        ('What two numbers does this program print, in order?\n\n```cpp\n' + program('int items = 23;\nint perBox = 5;\nstd::cout << items / perBox << "\\n";\nstd::cout << items % perBox << "\\n";') + '```', ['4 then 3', '4.6 then 3', '3 then 4'], 'a', 'Integer division counts four complete groups of five; the remainder is three.'),
        ('Why does this program print 3.5 rather than 3?\n\n```cpp\n' + program('int total = 7;\nint groups = 2;\ndouble average = static_cast<double>(total) / groups;\nstd::cout << average << "\\n";') + '```', ['Every division in C++ preserves fractions.', 'The cast makes an operand double before division.', 'The double result variable changes earlier integer division.'], 'b', 'Converting an operand before division requests floating-point division; converting an already truncated quotient would be too late.'),
        ('What does this complete program print?\n\n```cpp\n' + program('const int feeCents = 50;\nint totalCents = 2 * 125 + feeCents;\nstd::cout << std::fixed << std::setprecision(2);\nstd::cout << static_cast<double>(totalCents) / 100 << "\\n";', ['iomanip']) + '```', ['3', '3.00', '3.50'], 'b', 'Multiplication happens before addition, giving 300 cents. Fixed output with precision two displays 3.00.'),
    ],
    [
        ('What does this program print?\n\n```cpp\n' + program('int booked = 10;\nint limit = 10;\nstd::cout << std::boolalpha;\nstd::cout << (booked < limit) << "\\n";') + '```', ['true', 'false', '10'], 'b', 'Less than excludes equality, so ten is not less than ten.'),
        ('Which expression is true for the supplied facts?\n\n```cpp\nbool registered = true;\nbool hasBadge = false;\n```', ['registered && hasBadge', '!registered', 'registered || hasBadge'], 'c', 'OR is true when at least one operand is true. AND needs both, and NOT registered is false.'),
        ('Which word is printed?\n\n```cpp\n' + program('int minutes = 30;\nif (minutes < 30) {\n    std::cout << "Short" << "\\n";\n} else if (minutes < 60) {\n    std::cout << "Standard" << "\\n";\n} else {\n    std::cout << "Long" << "\\n";\n}') + '```', ['Short', 'Standard', 'Long'], 'b', 'Thirty fails the first comparison but passes the second. Only that branch of the chain runs.'),
        ('Why does this program print Desk only once, without Other?\n\n```cpp\n' + program('int code = 2;\nswitch (code) {\n    case 2:\n        std::cout << "Desk" << "\\n";\n        break;\n    default:\n        std::cout << "Other" << "\\n";\n        break;\n}') + '```', ['break exits the switch before the default statements.', 'default can never execute in any switch.', 'A case automatically stops at the next label.'], 'a', 'The explicit break prevents fallthrough. Without it, execution would continue into the default statements here.'),
    ]
]

def quote(value):
    return json.dumps(value, ensure_ascii=False)

written = []
def put(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
    written.append(str(path.relative_to(ROOT)))

vectors = []
assert len(RECORDS) == 24
for module, questions in zip(INVENTORY, QUIZZES):
    for lesson in module['lessons']:
        d = ROOT / module['directory'] / lesson['directory']
        r = RECORDS[lesson['slug']]
        meta = {'title': r['title'], 'slug': lesson['slug'], 'order': lesson['order'], 'language': 'cpp', 'runtime': 'pyodide', 'lesson_type': lesson['type'], 'summary': r['summary'], 'seo_title': r['title'] + ' | C++ Programming', 'seo_description': r['summary'], 'seo_keywords': ['C++14', lesson['slug'].replace('-', ' '), module['title']]}
        front = '---\n' + '\n'.join(k + ': ' + quote(v) for k, v in meta.items()) + '\n---\n\n'
        body = r['body']
        if lesson['type'] == 'coding':
            assert len(r['tasks']) == len(r['outputs']) == len(r['edits'])
            if '## Your Tasks' not in body:
                body += '\n\n## Your Tasks\n\n' + '\n'.join(str(i) + '. ' + task for i, task in enumerate(r['tasks'], 1))
                body += '\n\nEdit **main.cpp**, press **Run** to inspect the Console, then **Submit** to check these results.'
            if lesson['order'] == 8:
                body += '\n\nYou have completed this section’s practical program. Continue to the section quiz to check the ideas behind it.'
            put(d / 'main.cpp', r['starter'])
            solution = r['starter']
            prefixes = [solution]
            for old, new in r['edits']:
                assert solution.count(old) == 1, (lesson['slug'], old)
                solution = solution.replace(old, new)
                prefixes.append(solution)
            put(d / 'solution/main.cpp', solution)
            put(d / 'files.yaml', 'files:\n  - path: main.cpp\n')
            # Lines are checked exactly and independently. No learner scope is exposed.
            tests = []
            for i, expected in enumerate(r['outputs']):
                tests.append('test(' + quote('Task ' + str(i + 1) + ': ' + expected) + ', () => {\n    assert.equal(OUTPUT.trim().split(/\\r?\\n/).filter(line => line === ' + quote(expected) + ').length, 1);\n});')
            put(d / 'test.js', '\n\n'.join(tests) + '\n')
            vectors.append({'lesson': str(d.relative_to(ROOT)), 'prefixes': prefixes, 'outputs': r['outputs']})
        elif lesson['type'] == 'interactive':
            put(d / 'tests.yaml', 'blocks:\n  - index: 0\n    expected_output: "Hello, neighbor!"\n')
        put(d / 'lesson.md', front + body + '\n')
    qdir = ROOT / module['directory'] / 'quiz'
    put(qdir / 'index.yaml', 'title: ' + quote(module['title'] + ' Quiz') + '\n')
    assert len(questions) == 4
    for n, (body, options, correct, explanation) in enumerate(questions, 1):
        front = '---\ntype: single_choice\noptions:\n'
        for key, text in zip('abc', options):
            front += '  - id: ' + key + '\n    text: ' + quote(text) + '\n'
        front += 'correct: ' + quote(correct) + '\nexplanation: ' + quote(explanation) + '\n---\n\n'
        put(qdir / ('q%02d.md' % n), front + body + '\n')

report = ROOT / '.authoring/batch-01-03'
put(report / 'test-vectors.json', json.dumps(vectors, indent=2) + '\n')
put(report / 'authored-files.json', json.dumps(written + ['.authoring/batch-01-03/authored-files.json'], indent=2) + '\n')
print(json.dumps({'lessons': len(RECORDS), 'coding': len(vectors), 'quizzes': len(QUIZZES), 'authored_files': len(written)}))
