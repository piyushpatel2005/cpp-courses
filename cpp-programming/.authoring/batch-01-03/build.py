from pathlib import Path
import json

ROOT = Path('/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming')
INVENTORY = json.loads((ROOT / '.authoring/inventory.json').read_text())[:3]
RECORDS = {}

def program(body, headers=()):
    return '#include <iostream>\n' + ''.join('#include <' + h + '>\n' for h in headers) + '\nint main() {\n' + '\n'.join('    ' + line if line else '' for line in body.strip().splitlines()) + '\n    return 0;\n}\n'

def add(slug, title, summary, body, starter=None, edits=(), tasks=(), outputs=(), headers=(), hint=None):
    RECORDS[slug] = dict(title=title, summary=summary, body=body.strip(), starter=program(starter, headers) if starter is not None else None, edits=edits, tasks=tasks, outputs=outputs, hint=hint)

add('welcome-to-cpp', 'Welcome to C++', 'Run a small C++ program and connect its source text to its Console output.', r'''
A program is a set of instructions a computer can carry out. In this course, you will write small C++ programs that display messages, calculate useful values, and make decisions. You do not need to install anything to begin: the examples and coding lessons run here.

Start with a program that writes a greeting. Press **Run** on the code block below. The Console should show `Hello, neighbor!`.

```cpp run
#include <iostream>

int main() {
    std::cout << "Hello, neighbor!" << "\n";
    return 0;
}
```

The code is the **source**: the instructions you can read and change. Before those instructions run, a compiler checks and translates them. The Console displays the program's **output**. Source and output are different: you will see the greeting, not the surrounding C++ punctuation.

## Read just the message line first

`std::cout` is C++'s standard output stream. Think of `<<` as sending the value on its right into that stream. The text between double quotes is a string literal: text written directly in the program. The quotes mark where the text starts and ends; they are not printed.

`"\n"` means a newline, so subsequent output starts on a new line. The semicolon ends the instruction. For now, leave the surrounding `#include`, `main`, braces, and `return` in place. We will read those parts shortly.

This block is a worked example, not an editable assignment. In the next lesson, the **main.cpp** editor will contain a similar program. You will change one message, press **Run** to see what happened, then press **Submit** to check the requested result. An unsuccessful check means there is something to adjust; you can edit and try again.
''')

add('change-a-message', 'Change a Message', 'Edit a quoted message without changing the surrounding C++ instruction.', r'''
A community room needs a short opening notice. The program in **main.cpp** already runs, but its message says `Room closed`. Your first change is only to the words inside the double quotes.

Look at a different notice:

```cpp
#include <iostream>

int main() {
    std::cout << "Library open" << "\n";
    return 0;
}
```

This prints `Library open`. The spaces inside the quotes belong to the message. The spaces around `<<` make the code easier to read but are not printed. Keep both pairs of double quotes, both `<<` operators, and the semicolon. These are C++ notation, not part of the notice.

In the editor, click inside `Room closed` and replace only those words. The `"\n"` after the message is a separate string that ends the output line. Do not replace it with the two ordinary letters `n` and `l`, or press Enter inside the message itself.

## Your Tasks

1. Change the message to print exactly `Community room open`.

Press **Run** to compile and run your edited **main.cpp**. Read the Console and compare spelling, capitalization, and spaces with the requested line. Then press **Submit** to check your answer. If the compiler reports an error, first look for a missing quote or semicolon near the edited line. You do not need to change `main` or add any new files.
''', 'std::cout << "Room closed" << "\\n";', [('"Room closed"', '"Community room open"')], ['Change the message to print exactly `Community room open`.'], ['Community room open'])

add('write-two-lines', 'Write Two Lines', 'Write two output statements and give each message its own line.', r'''
An announcement is easier to scan when its heading and location are on separate lines. A C++ program does not automatically move to a new line after every output statement. You choose where line breaks go.

Here is a complete two-line notice for a different event:

```cpp
#include <iostream>

int main() {
    std::cout << "Repair cafe" << "\n";
    std::cout << "Workshop 2" << "\n";
    return 0;
}
```

The first statement sends a message and a newline to `std::cout`. The second statement then starts on the next output line. Instructions inside `main` run in their written order, from top to bottom. Reversing these two statements would reverse the lines in the Console.

The editor supplies the surrounding program, but leaves the two output statements for you to write. Put each statement at its matching comment, between the opening `{` and closing `}` of `main`, before `return 0;`. A line beginning with `//` is a note for the reader; it is not an output instruction.

## Your Tasks

1. At the first comment, write a statement that prints `Book swap` followed by a newline.
2. At the second comment, write a statement that prints `Room 4` followed by a newline.

Press **Run** and check that the Console contains two lines in that order, not two messages stuck together. Then **Submit**. You can finish the first statement and submit before writing the second; its check is independent.
''', '// Add the heading here.\n// Add the location here.', [('// Add the heading here.', 'std::cout << "Book swap" << "\\n";'), ('// Add the location here.', 'std::cout << "Room 4" << "\\n";')], ['At the first comment, write a statement that prints `Book swap` followed by a newline.', 'At the second comment, write a statement that prints `Room 4` followed by a newline.'], ['Book swap','Room 4'])

add('read-a-program', 'Read a Program', 'Recognize the header, main function, statements, and braces in a small C++ source file.', r'''
You have changed the message and written output statements. Now read the frame that makes those instructions into a complete program.

```cpp
#include <iostream>

int main() {
    std::cout << "Doors open" << "\n";
    return 0;
}
```

## The line before main

`#include <iostream>` makes the standard input/output declarations available, including `std::cout`. A **header** supplies declarations that help the compiler understand names used by your program. This include line is not an ordinary statement and has no semicolon.

The `std::` prefix says that `cout` belongs to the standard library's namespace, a named group that keeps library names organized. Keep that prefix when you use `cout` in this course.

## Where execution begins

`main` is the program's entry function. A **function** groups instructions under a name; later you will write your own. In `int main()`, `int` describes the integer status returned when this function finishes. The parentheses are part of the function notation. Here they are empty.

The opening `{` and closing `}` enclose the function's **body**. Indenting the lines inside makes that boundary easier for people to see. The braces, rather than the indentation, establish the boundary for C++.

`std::cout << "Doors open" << "\n";` is a statement that produces output. `return 0;` ends `main` and reports successful completion. It does not print the number zero.

## Read an error as a clue

The compiler checks source before running it. A missing quote, unknown name, or missing semicolon can prevent execution. Start with the first reported location and check that line and the preceding line; the compiler may notice a mistake just after it occurred. Correct one issue, then run again.

A program can also compile and still print the wrong message. Compilation checks whether the code is valid; comparing output checks whether it does what you intended. Both habits matter.
''')

add('comments-and-spacing', 'Comments and Spacing', 'Use comments to distinguish a planning note from an active output statement.', r'''
Sometimes you want to keep a note in the source without showing it to the person reading the program's output. A **comment** is source text that the compiler ignores.

`//` starts a comment that continues to the end of that source line. It can occupy a line on its own or follow a statement:

```cpp
#include <iostream>

int main() {
    // This notice belongs at the entrance.
    std::cout << "Please sign in" << "\n"; // A visible message
    return 0;
}
```

Only `Please sign in` appears in the Console. The notes do not need quotes because they are comments, not string literals. C++ also supports comments between `/*` and `*/`, which can span lines. Use short `//` notes here; they make it clear which line is being discussed.

A commented-out statement does not execute. Removing its leading `//` turns it back into code, provided the remaining text is a complete valid statement. This is useful while preparing a notice, but do not remove `//` from ordinary English notes: English is not automatically C++.

Blank lines and indentation outside quoted strings help organize source. They do not add spaces or blank lines to the output. The spaces inside `"Collect name tags"`, on the other hand, are part of the message.

The starter has one explanatory comment and one prepared, commented-out output statement. Keep the explanatory note. Activate only the statement, preserving its indentation, quotes, and semicolon.
''', '// Display the instruction below at the entrance.\n// std::cout << "Collect name tags" << "\\n";', [('// std::cout', 'std::cout')], ['Remove the leading `//` from the prepared output statement so it prints `Collect name tags`.'], ['Collect name tags'])

add('name-a-value', 'Name a Value', 'Initialize a named integer and use an existing output statement to display its value.', r'''
A notice can contain data as well as fixed words. If the room has a certain number of chairs, a useful name lets the program remember that count.

A **variable** is a named object that stores a value. This declaration creates and initializes one:

```cpp
#include <iostream>

int main() {
    int tables = 6;
    std::cout << "Tables: " << tables << "\n";
    return 0;
}
```

Read `int tables = 6;` as: create an integer variable named `tables`, with the initial value `6`. `int` is the type; it stores whole numbers such as counts. The name is chosen by the programmer. The equals sign supplies the starting value here, and the semicolon ends the declaration.

The output statement uses `tables` without quotes, so it prints the stored number. Writing `"tables"` would instead print those six letters. Chaining `<<` lets a label, a value, and a newline share one output statement. C++ does not add a space between them automatically; the label contains its own trailing space.

Choose names that explain what the values mean. Names may contain letters, digits, and underscores, but cannot begin with a digit or contain spaces. Uppercase and lowercase differ: `chairs` and `Chairs` are different names. Language words such as `int` are reserved.

In **main.cpp**, `chairs` is already declared with a placeholder value of zero. The output line is supplied so your one change is the initial count. Leave that line in place and change the number in the declaration.
''', 'int chairs = 0;\nstd::cout << "Chairs: " << chairs << "\\n";', [('int chairs = 0;', 'int chairs = 18;')], ['Initialize `chairs` to `18` so the supplied output shows `Chairs: 18`.'], ['Chairs: 18'])

add('update-a-value', 'Update a Value', 'Assign a new value to an existing integer variable without declaring it again.', r'''
A stored value can change while the program runs. Suppose a delivery changes the number of trays available:

```cpp
#include <iostream>

int main() {
    int trays = 3;
    trays = 7;
    std::cout << "Trays: " << trays << "\n";
    return 0;
}
```

The declaration `int trays = 3;` creates the variable and gives it its first value. The later statement `trays = 7;` assigns a replacement value to that same variable. It does not create another variable, so it does not repeat `int`.

By the time the output statement runs, `trays` holds `7`. The old value is no longer the current value. Assignment is an instruction to store something, not a mathematical claim that the old and new values are equal.

Order matters. A print placed before the assignment would see the earlier value; a print after it sees the new one. The assignment does not travel backward and alter output that has already been written.

In the starter, the room initially has `12` chairs. A later update needs to record that the available count is now `20`. Add the assignment at the marked position, before the supplied output. Do not change the original declaration: keeping both lines makes the change over time visible in the source.

You will soon calculate new values from old ones. For now, use a direct replacement number. This keeps the difference between **declaring** a name and **assigning** an existing name clear.
''', 'int chairs = 12;\n// Record the updated count here.\nstd::cout << "Available chairs: " << chairs << "\\n";', [('// Record the updated count here.', 'chairs = 20;')], ['Assign `20` to the existing `chairs` variable at the comment. The supplied output should become `Available chairs: 20`.'], ['Available chairs: 20'])

add('announcement-card', 'Build an Announcement Card', 'Combine a heading and a named count into a small community-event announcement.', r'''
Put the section's pieces together in a small announcement for a community workshop. The card needs a heading and the number of available places. Fixed text belongs inside quotes; a count belongs in an integer variable.

A similar card for a different activity could be written like this:

```cpp
#include <iostream>

int main() {
    int seats = 8;
    std::cout << "Poetry circle" << "\n";
    std::cout << "Seats: " << seats << "\n";
    return 0;
}
```

The name `seats` describes the data, while `"Seats: "` is the label shown to a reader. Those two pieces have different jobs, even though their words are similar. The label includes a space after the colon. Each output statement ends its own line.

For your card, the starter already has the count's declaration and its output statement. You will write the heading statement and replace the placeholder count. Treat these as two small changes rather than rewriting the whole program. The comments identify where work belongs; the existing `#include`, `main`, and `return` remain useful.

Run after the first change if you want to see the card take shape. The count will still be zero until you complete the second change. That is expected: a working program can be unfinished without being broken.
''', 'int places = 0;\n// Add the heading here.\nstd::cout << "Places: " << places << "\\n";', [('// Add the heading here.', 'std::cout << "Community workshop" << "\\n";'), ('int places = 0;', 'int places = 24;')], ['At the heading comment, print `Community workshop` followed by a newline.', 'Initialize `places` to `24` so the supplied second line reads `Places: 24`.'], ['Community workshop', 'Places: 24'])

# Module 2
add('choose-a-type', 'Choose a Type', 'Use int for a count, double for a measurement, and std::string for a name.', r'''
A program may remember a count, a measurement, and a name. These values need different **types**. A type tells C++ what kind of value a variable stores and which operations make sense for it.

| Type | Use here | Example value |
| --- | --- | --- |
| `int` | Whole-number counts | `9` |
| `double` | Numbers that may have a fractional part | `1.5` |
| `std::string` | Text | `"West room"` |

```cpp
#include <iostream>
#include <string>

int main() {
    int boxes = 9;
    double weight = 1.5;
    std::string label = "West room";
    std::cout << boxes << "\n";
    std::cout << weight << "\n";
    std::cout << label << "\n";
    return 0;
}
```

`<string>` provides `std::string`; include it when using that type. The text value uses double quotes. Numeric values do not: `"9"` is text, while `9` is a number.

`double` is a floating-point type. It can represent fractional measurements, but many decimal fractions are only approximations in binary storage. We will use integer cents for exact small price calculations and convert for display later. A whole-number count does not need a fractional part, so `int` is a clearer choice for boxes or people.

The starter supplies three initialized variables and three labeled output statements. Each placeholder is valid for its type, so you can run the program before doing any work. Replace the values one at a time; do not put a measurement in the text label or change the types to make the output look right.
''', 'int guests = 0;\ndouble hours = 0.0;\nstd::string room = "Pending";\nstd::cout << "Guests: " << guests << "\\n";\nstd::cout << "Hours: " << hours << "\\n";\nstd::cout << "Room: " << room << "\\n";', [('int guests = 0;', 'int guests = 14;'), ('double hours = 0.0;', 'double hours = 2.5;'), ('std::string room = "Pending";', 'std::string room = "Oak Hall";')], ['Initialize the `int` variable `guests` to `14`.', 'Initialize the `double` variable `hours` to `2.5`.', 'Initialize the `std::string` variable `room` to `"Oak Hall"`.'], ['Guests: 14', 'Hours: 2.5', 'Room: Oak Hall'], ['string'])

add('characters-and-booleans', 'Characters and Booleans', 'Store a one-character code with char and a yes-or-no fact with bool.', r'''
Not every small value is a count. A room can have a one-letter zone code, and a booking can have a yes-or-no status. C++ has types for both.

A `char` stores a single character value. Write a character literal with **single quotes**, such as `'B'`. A `bool` stores one of the two logical values `true` and `false`. These are C++ keywords, so they have no quotes.

```cpp
#include <iostream>

int main() {
    char shelf = 'C';
    bool reserved = false;
    std::cout << "Shelf: " << shelf << "\n";
    std::cout << std::boolalpha;
    std::cout << "Reserved: " << reserved << "\n";
    return 0;
}
```

This prints the shelf character and then `Reserved: false`. Normally, `std::cout` displays booleans as `1` and `0`. The supplied `std::boolalpha` changes boolean output to the words `true` and `false`. It changes how the value is displayed, not the value itself, and remains in effect for later boolean output on that stream.

Compare `'C'` and `"C"`: the first is one character literal; the second is a text literal. Use `char` for the single-character code requested here, and `std::string` for names or longer labels. Do not try to put a whole room name between single quotes.

The starter already configures readable boolean output. Your changes are only the two initial values. A true status means the room is open; it is not the string `"true"` and not a message you need to print separately.
''', 'char zone = \'?\';\nbool open = false;\nstd::cout << "Zone: " << zone << "\\n";\nstd::cout << std::boolalpha;\nstd::cout << "Open: " << open << "\\n";', [("char zone = '?';", "char zone = 'A';"), ('bool open = false;', 'bool open = true;')], ["Set `zone` to the character `'A'`.", 'Set the boolean `open` to `true`.'], ['Zone: A', 'Open: true'])

add('keep-a-constant', 'Keep a Constant', 'Name a fixed capacity with const and initialize it once.', r'''
Some values should change as a program runs; others are fixed rules. The number of visitors can change, but the approved capacity of a room should not accidentally be overwritten while counting them.

Place `const` before a type to make an object non-modifiable through that name:

```cpp
#include <iostream>

int main() {
    const int tablesPerRoom = 5;
    std::cout << "Tables per room: " << tablesPerRoom << "\n";
    return 0;
}
```

`const int` still stores an integer. The extra word says that, after initialization, the program must not assign a replacement value to this object. Give it its value in the declaration. A later assignment to this constant would be rejected by the compiler, so the complete example contains no such assignment.

A meaningful constant name explains a number's role. Seeing `tablesPerRoom` in a calculation tells a reader more than seeing an unexplained `5`. Constants also give you one place to edit a rule when preparing a new version of the source.

That last point is important: `const` does not prevent **you** from editing the source code before the next run. It prevents the running program's instructions from changing the initialized object. You may change the initializer and compile again.

The starter contains `const int capacity = 0;`. Zero is a temporary value, not the real room limit. Replace its initializer with the approved capacity while retaining `const int`. The existing output statement will show whether the new source value has been used.
''', 'const int capacity = 0;\nstd::cout << "Capacity: " << capacity << "\\n";', [('const int capacity = 0;', 'const int capacity = 30;')], ['Initialize the existing `const int capacity` to `30`, keeping it constant.'], ['Capacity: 30'])

add('arithmetic-and-precedence', 'Arithmetic and Precedence', 'Build arithmetic expressions and use parentheses to control grouping.', r'''
A stored number becomes useful when the program calculates with it. An **expression** combines values and operators to produce another value. For example, `4 + 3` produces `7`.

| Operator | Meaning |
| --- | --- |
| `+` | Add |
| `-` | Subtract |
| `*` | Multiply |
| `/` | Divide |

C++ evaluates multiplication and division before addition and subtraction. Parentheses group an expression so it is evaluated first. Compare these two calculations:

```cpp
#include <iostream>

int main() {
    int first = 4 + 3 * 2;
    int second = (4 + 3) * 2;
    std::cout << first << "\n";
    std::cout << second << "\n";
    return 0;
}
```

The first result is `10`: multiply first, then add. The second is `14`: add the grouped values, then multiply. Within the same precedence level, these arithmetic operators group from left to right. You do not need to memorize a large precedence table to write clear calculations; use parentheses when grouping helps explain the intent.

In the starter, three packs contain six cups each, and four extra cups are available. There are also two identical tables, each needing a main group of five chairs and an extra group of two. The fixture values are supplied. Replace each zero result with an expression using those names.

You are calculating quantities, not joining text. Keep the numbers unquoted and let the supplied output statements display the results. Use `*` for multiplication; a letter `x` is not C++'s multiplication operator.
''', 'int packs = 3;\nint cupsPerPack = 6;\nint spareCups = 4;\nint tables = 2;\nint mainChairs = 5;\nint extraChairs = 2;\nint cups = 0;\nint chairs = 0;\nstd::cout << "Cups: " << cups << "\\n";\nstd::cout << "Chairs: " << chairs << "\\n";', [('int cups = 0;', 'int cups = packs * cupsPerPack + spareCups;'), ('int chairs = 0;', 'int chairs = tables * (mainChairs + extraChairs);')], ['Initialize `cups` with the pack count multiplied by cups per pack, plus the spare cups. The result should be `Cups: 22`.', 'Initialize `chairs` by multiplying `tables` by the parenthesized sum of `mainChairs` and `extraChairs`. The result should be `Chairs: 14`.'], ['Cups: 22','Chairs: 14'])

add('division-and-remainders', 'Division and Remainders', 'Use integer division for complete groups and remainder for the items left over.', r'''
Suppose you have `17` markers and want packs of `5`. You can make three full packs, with two markers left over. Two C++ operators answer those two questions.

When **both operands are integers**, `/` performs integer division. It discards the fractional part, truncating toward zero. For the nonnegative counts in this lesson, that means the number of complete groups. `%` gives the integer remainder.

```cpp
#include <iostream>

int main() {
    int markers = 17;
    int perPack = 5;
    std::cout << "Full packs: " << markers / perPack << "\n";
    std::cout << "Left over: " << markers % perPack << "\n";
    return 0;
}
```

This prints `Full packs: 3` and `Left over: 2`. The calculation fits back together: full packs multiplied by pack size, plus the leftover count, recovers the original number of markers.

The divisor must not be zero. There is no meaningful number of zero-sized groups, and integer division or remainder by zero is unsafe. The starter supplies a positive group size; keep it unchanged.

Integer division is not always the right operation. If you wanted an average that can have a fractional part, discarding that fraction would lose information. The next lesson shows how to request floating-point division. Here, complete groups are exactly what we need.

Your data describes `29` name tags bundled in groups of `6`. Two independent result variables have safe zero placeholders. Use the original tag count for both calculations rather than altering it after the first one; both answers describe the same starting supply.
''', 'int tags = 29;\nint perBundle = 6;\nint bundles = 0;\nint loose = 0;\nstd::cout << "Bundles: " << bundles << "\\n";\nstd::cout << "Loose tags: " << loose << "\\n";', [('int bundles = 0;', 'int bundles = tags / perBundle;'), ('int loose = 0;', 'int loose = tags % perBundle;')], ['Initialize `bundles` using integer division of `tags` by `perBundle`, producing `Bundles: 4`.', 'Initialize `loose` using the remainder of `tags` divided by `perBundle`, producing `Loose tags: 5`.'], ['Bundles: 4','Loose tags: 5'])

add('convert-a-number', 'Convert a Number', 'Convert an operand to double before division to preserve a fractional result.', r'''
A result can be stored in a `double` and still lose a fraction before it reaches that variable. The types used **during the calculation** determine how division works.

Consider seven liters shared between two containers:

```cpp
#include <iostream>

int main() {
    int liters = 7;
    int containers = 2;
    double wholeFirst = liters / containers;
    double share = static_cast<double>(liters) / containers;
    std::cout << wholeFirst << "\n";
    std::cout << share << "\n";
    return 0;
}
```

The first line prints `3`, not `3.5`. Both division operands are integers, so the division discards the fraction. Storing that already-computed `3` in a `double` cannot recover it.

`static_cast<double>(liters)` explicitly converts the value of `liters` to `double` for this expression. The word between angle brackets is the destination type; the value to convert goes in parentheses. With a floating-point operand, division produces a floating-point result. The second line prints `3.5`.

The original `liters` variable remains an integer and keeps its value. A cast here produces a converted value; it does not rewrite the variable's declaration. Converting the **finished** integer quotient would be too late, so place the cast around an operand before `/`.

Your starter divides `9` meters of ribbon between `2` displays. Both input counts remain integers. Replace the result placeholder with the calculation, converting `meters` to `double` before dividing. The output statement is already supplied, and the nonzero divisor keeps the calculation safe.
''', 'int meters = 9;\nint displays = 2;\ndouble perDisplay = 0.0;\nstd::cout << "Meters per display: " << perDisplay << "\\n";', [('double perDisplay = 0.0;', 'double perDisplay = static_cast<double>(meters) / displays;')], ['Initialize `perDisplay` using `static_cast<double>(meters) / displays`, so the supplied line reads `Meters per display: 4.5`.'], ['Meters per display: 4.5'])

add('format-a-price', 'Format a Price', 'Display an integer-cent price with exactly two digits after the decimal point.', r'''
Prices usually show two digits after the decimal point, even when the last digit is zero. Calculation and presentation are different jobs: keep an exact small amount in integer cents, then choose a display format.

`<iomanip>` provides formatting tools called **stream manipulators**. They are sent to `std::cout` with `<<`, like values, but configure later output rather than printing a label.

```cpp
#include <iostream>
#include <iomanip>

int main() {
    int cents = 725;
    double dollars = static_cast<double>(cents) / 100;
    std::cout << std::fixed << std::setprecision(2);
    std::cout << "Price: $" << dollars << "\n";
    return 0;
}
```

`std::fixed` requests ordinary fixed decimal notation. With that setting, `std::setprecision(2)` requests two digits after the decimal point. The example prints `Price: $7.25`. A value of `7.5` would display as `7.50`, and a whole value of `7` would display as `7.00`.

Use both manipulators together for this purpose. Without `std::fixed`, precision has a different meaning: it controls significant digits rather than a fixed count of decimal places. These settings persist for subsequent floating-point output on the stream.

Formatting does not make floating-point storage exact and does not change the original cents. It only controls the text shown to the reader. The program has already converted `450` cents into a dollar value. Your job is to add the formatting statement **before** the supplied price output, not to replace the price with a hardcoded text string.
''', 'int cents = 450;\ndouble dollars = static_cast<double>(cents) / 100;\n// Configure price formatting here.\nstd::cout << "Price: $" << dollars << "\\n";', [('// Configure price formatting here.', 'std::cout << std::fixed << std::setprecision(2);')], ['Configure `std::cout` with `std::fixed` and `std::setprecision(2)` at the comment so the price prints as `Price: $4.50`.'], ['Price: $4.50'], ['iomanip'])

add('calculate-a-receipt', 'Calculate a Receipt', 'Calculate a purchase total in cents and convert the result only for display.', r'''
Prepare a short receipt for workshop notebooks. There are three notebooks at `275` cents each, plus a delivery charge of `125` cents. The receipt should show the item subtotal and the final amount due.

Keep each calculation in cents until it is time to display dollars. For these small whole-number amounts, multiplication and addition stay exact. For example, two pens at `150` cents each give an item total of `300` cents. Adding a `50`-cent fee gives `350` cents. Only the displayed dollar amount needs a conversion.

The starter already supplies the quantities, formatting, conversion, and output statements. Two result variables are unfinished. First calculate the item subtotal. Then calculate the amount due from that subtotal and the delivery charge. This is a small dependency: the final amount should reuse the subtotal, not repeat the multiplication or use a copied answer.

The supplied `static_cast<double>(...)/100` expressions convert cents for display. The formatting statement keeps two decimal places. You can focus on the arithmetic without also writing presentation code.

After completing only the subtotal, the first receipt line should be correct while the final amount is still the placeholder. Finish the second calculation to complete the receipt. This is a useful way to build larger programs: verify one meaningful intermediate result before relying on it in the next step.
''', 'int quantity = 3;\nint unitCents = 275;\nint deliveryCents = 125;\nint subtotalCents = 0;\nint totalCents = 0;\nstd::cout << std::fixed << std::setprecision(2);\nstd::cout << "Subtotal: $" << static_cast<double>(subtotalCents) / 100 << "\\n";\nstd::cout << "Amount due: $" << static_cast<double>(totalCents) / 100 << "\\n";', [('int subtotalCents = 0;', 'int subtotalCents = quantity * unitCents;'), ('int totalCents = 0;', 'int totalCents = subtotalCents + deliveryCents;')], ['Initialize `subtotalCents` by multiplying `quantity` and `unitCents`. The supplied first line should read `Subtotal: $8.25`.', 'Initialize `totalCents` by adding `deliveryCents` to `subtotalCents`. The supplied second line should read `Amount due: $9.50`.'], ['Subtotal: $8.25', 'Amount due: $9.50'], ['iomanip'])
