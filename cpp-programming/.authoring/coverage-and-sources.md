# Coverage and source decisions

This course is original teaching material, not a reproduction or translation of either reference site. The references informed topic selection and safety checks; lesson prose, fixtures, tasks, quizzes, projects and artwork were authored for this course. Source page headings are not a claim that every lesson on either site is covered.

## Research ledger

- LearnCpp contents: https://www.learncpp.com/ — surveyed foundations, functions, debugging, references, records, containers, ownership, templates, and polymorphism.
- W3Schools C++ contents: https://www.w3schools.com/cpp/ — cross-checked beginner syntax and standard-library breadth, including list, deque, stack, queue, set, map, friends and math.
- LearnCpp language-standard guidance: https://www.learncpp.com/cpp-tutorial/configuring-your-compiler-choosing-a-language-standard/ — distinguishes language versions and compiler configuration. Our C++14 scope is a constraint of the checked-out runtime, not a claim that C++14 is the newest standard or LearnCpp's recommendation.
- LearnCpp unique ownership: https://www.learncpp.com/cpp-tutorial/stdunique_ptr/ — cross-checked make_unique, move transfer, null checks and ownership boundaries. Prefer ordinary containers for collections.
- LearnCpp iterators: https://www.learncpp.com/cpp-tutorial/introduction-to-iterators/ — iterator concepts and traversal.
- LearnCpp lambda capture: https://www.learncpp.com/cpp-tutorial/lambda-captures/ — capture semantics.
- W3Schools templates: https://www.w3schools.com/cpp/cpp_templates.asp — function versus class templates; introductory type parameter vocabulary.
- W3Schools iterators: https://www.w3schools.com/cpp/cpp_iterators.asp — begin/end and dereferencing; end is not an element.
- W3Schools memory overview: https://www.w3schools.com/cpp/cpp_memory_management.asp — automatic versus manually managed memory. Do not grade fixed native type sizes or suggest manual allocation is the default.
- C++ Core Guidelines: https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rr-raii — R.1/R.5/R.11/R.21/R.23 inform the preference for scoped objects, containers, RAII and unique ownership. This course does not adopt its newer-language APIs where the runtime lacks them.

## Curriculum map

| Our section | Reference topic families | Course decision |
| --- | --- | --- |
| First Steps | Both: output, syntax, variables, comments | First editable change before a detailed program breakdown |
| Values and Calculations | Both: types, constants, operators, conversion | Initialized values; integer cents before formatted prices |
| Making Decisions | Both: comparisons, logic, branches, switch | Small visible branches and boundaries |
| Repeating Work | Both: loops, break/continue | Conceptual repetition before loop syntax |
| Functions and Scope | Both: parameters, return, scope, overloads/defaults | Supplied callers isolate each learner change |
| Working with Text | Both: strings; LearnCpp: streams | Prefilled string streams instead of unavailable stdin |
| Arrays and Vectors | Both: arrays, vectors, multidimensional data | std::array/vector before legacy raw-array context |
| References and Pointers | Both: references, pointer access; LearnCpp: const/lifetime | Separate aliases, pointer storage and lifetime |
| Structs and Enumerations | Both: structs/enums | Records before class invariants |
| Classes and Objects | Both: construction, encapsulation, copying, friends | Small coherent object behaviors |
| Lifetime and Ownership | LearnCpp: destructors, allocation, unique_ptr/move; W3Schools: memory | Raw allocation as context, then RAII |
| Algorithms and Containers | Both: algorithms/iterators; W3Schools: container families | Half-open ranges, captures, useful container choice |
| Reusable Code | Both: namespaces/templates/recursion; LearnCpp: aliases, assertions, operators, callbacks | Ordinary callable and class concepts precede templates |
| Inheritance and Polymorphism | Both: inheritance/virtual; LearnCpp: slicing, RTTI, virtual destruction | Safe pointer casts and composition alternative |
| Reliable Small Programs | Both: debugging/math; LearnCpp: flags, limits, random generation | Status returns, seeded repeatability, safe arithmetic |
| Reading Club Project | Original integration project | In-memory, single-file stages preserve completed earlier work |

## Deliberate boundaries

The browser source transport is single-file. Terminal stdin/argv, learner-authored headers and multi-file builds, disk-file exercises, debugger controls, clock timing, random_device, exception unwinding, shared_ptr/weak_ptr and newer-standard-only APIs are not coding requirements. No simulated outputs stand in for missing execution. These boundaries come from local runner inspection and browser probes, not from limitations of C++ itself.

Some supported but specialist material is intentionally not expanded into a beginner topic: elaborate multiple-inheritance graphs, template metaprogramming, manual copy/move implementations for owning raw pointers, custom allocators and low-level type punning. A course can be broad without presenting every legal language construct as a good first technique.

The actual learner checks observe program output. Browser acceptance also uncovered a bundled-library edge case: the default integer `std::sort(begin, end)` overload pulls an unresolved `__lttf2` symbol. The course therefore teaches and verifies `std::sort(begin, end, comparison)` with an explicit named comparison. This is real standard-library sorting, not a simulated replacement.

The output checks do not prove that a particular algorithm, loop or ownership technique was used; hardcoded output can bypass that learning objective. Tasks ask for the intended technique, and supplied caller probes exercise multiple cases where useful. Author-side native and browser checks verify reference behavior, not plagiarism resistance.

See inventory.json for exact ordered lesson identities. Runtime acceptance and source-hash records are separate from this coverage plan. Local checked-out assets are not evidence for a remotely deployed CDN bundle.
