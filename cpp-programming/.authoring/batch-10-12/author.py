from pathlib import Path
import json, textwrap
ROOT=Path('/Users/piyush.patel/IdeaProjects/cpp-courses/cpp-programming')
REPORT=ROOT/'.authoring/batch-10-12'
DATA=[]
def add(slug,title,summary,prose,example,after,starter,steps):
    DATA.append(dict(slug=slug,title=title,summary=summary,prose=prose,example=example,after=after,starter=starter,steps=steps))
def clean(s):
    import re
    s=s.replace("'\n'", "'\\n'")
    s=re.sub(r'"([^"\n]*)\n"', lambda m: '"'+m.group(1)+'\\n"', s)
    return textwrap.dedent(s).strip()+'\n'

add('introduce-a-class','Introduce a Class','Keep a counter and its operations together in a class.',
'''A visitor counter has both a number and an action: record another arrival. A class lets you describe those together. Like a struct, it defines a type from which you can create objects. Each object has its own non-static data members. Calling a member function on one object changes that object's data, not every object of the class.

The class body ends with `};`, including the semicolon. Inside it, `private:` marks details that outside code cannot access directly. `public:` marks operations that other code may call. These labels apply until another access label appears. Classes are private by default; structs are public by default. Both can have data and functions.

A member function is written much like a function you already know, but inside the class it can use that object's member names directly. The dot in `meter.tick()` selects an operation on `meter`. Its empty parentheses mean this call supplies no arguments.''',
'''#include <iostream>
class Meter {
private:
    int ticks = 4;
public:
    void tick() { ticks += 1; }
    int read() { return ticks; }
};
int main() {
    Meter meter;
    meter.tick();
    std::cout << meter.read() << '\n';
}''',
'''The example prints `5`. The caller asks the object to change itself rather than assigning to `ticks` directly. A public reading function provides controlled access to the stored value. In the editor, two separate counters help you check that only the counter receiving an arrival changes. The output statements are supplied; your work belongs inside the two member functions.''',
'''#include <iostream>
class VisitorCounter {
private:
    int visitors = 0;
public:
    void arrive() { /* TODO: record one visitor. */ }
    int count() { return -1; } // TODO: read the stored count.
};
int main() {
    VisitorCounter morning;
    morning.arrive();
    morning.arrive();
    std::cout << "Morning: " << morning.count() << '\n';
    VisitorCounter evening;
    std::cout << "Evening: " << evening.count() << '\n';
}''',[
('Make `count()` return the stored `visitors` value. The untouched evening counter should report `Evening: 0`.', 'return -1;', 'return visitors;', ['Evening: 0']),
('Make `arrive()` increase `visitors` by one. The two supplied calls should produce `Morning: 2`.', '/* TODO: record one visitor. */', 'visitors += 1;', ['Morning: 2'])])

add('initialize-with-a-constructor','Initialize with a Constructor','Give each new object its starting state using a constructor initializer list.',
'''A counter that always starts at zero is useful, but some objects need values at creation. A constructor runs when an object is initialized. It has the same name as the class and no return type—not even `void`. Its parameters describe the information needed to create the object.

The colon after the parameter list starts a member initializer list. In `Score(int start) : points(start) {}`, the member `points` is initialized from the parameter `start` before the constructor body runs. This is initialization, not a later assignment. If you initialize several members, separate their entries with commas. Actual initialization follows the order in which the members are declared in the class, so write the list in that same order.

`Score board(7);` creates an object called `board` and supplies `7` to its constructor. This is different from calling an ordinary member function on an object that already exists.''',
'''#include <iostream>
class Score {
private:
    int points;
public:
    Score(int start) : points(start) {}
    int read() { return points; }
};
int main() {
    Score board(7);
    std::cout << board.read() << '\n';
}''',
'''The empty constructor body is intentional: the initializer list already did the work. The example prints `7`. In the task, a ticket stores a price in whole cents and a quantity. The supplied `total()` multiplies them. Two tickets with different arguments help reveal a constructor that accidentally ignores a parameter. Keep the output calls unchanged and initialize the members from the matching arguments.''',
'''#include <iostream>
class Ticket {
private:
    int cents;
    int quantity;
public:
    Ticket(int price, int count) : cents(0), quantity(count) {} // TODO
    int total() { return cents * quantity; }
};
int main() {
    Ticket adult(350, 2);
    Ticket child(125, 3);
    std::cout << "Adult cents: " << adult.total() << '\n';
    std::cout << "Child cents: " << child.total() << '\n';
}''',[
('Initialize `cents` from the constructor parameter `price`, rather than zero. The supplied tickets should total `700` and `375` cents.', 'cents(0)', 'cents(price)', ['Adult cents: 700','Child cents: 375'])])

add('protect-an-invariant','Protect an Invariant','Reject a withdrawal that would make a stored balance negative.',
'''A private member is useful when not every value makes sense. A prepaid balance should never become negative. A condition that must remain true for every valid object is called an **invariant**. Here the invariant is `cents >= 0`.

The constructor establishes a valid starting state. Public operations must preserve it. A withdrawal can report success with a `bool`: return `false` before changing anything when the amount is invalid, or update the balance and return `true` when it is allowed. This makes failure an ordinary result that the caller can inspect.

Check before changing the member. Subtracting first and checking afterward would briefly create an invalid state and require recovery. Reject negative amounts too: subtracting a negative number would add credit rather than spend it. Zero is allowed here and leaves the balance unchanged.''',
'''#include <iostream>
class Seats {
private:
    int available = 6;
public:
    bool reserve(int requested) {
        if (requested < 0 || requested > available) { return false; }
        available -= requested;
        return true;
    }
    int left() { return available; }
};
int main() {
    Seats hall;
    std::cout << hall.reserve(8) << ' ' << hall.left() << '\n';
}''',
'''The example prints `0 6`: a failed reservation does not consume seats. Boolean output uses `0` for false and `1` for true unless you request another format. In the editor, the balance constructor is already supplied and normalizes a negative starting amount to zero. Each probe uses its own wallet so the accepted-payment task does not depend on completing the rejection task first. Both paths belong in the same member function, with the rejection guard before the subtraction.''',
'''#include <iostream>
class Wallet {
private:
    int cents;
public:
    Wallet(int start) : cents(start < 0 ? 0 : start) {}
    bool spend(int amount) {
        // TODO: reject an invalid amount here.
        // TODO: subtract an accepted amount here.
        return true;
    }
    int balance() { return cents; }
};
int main() {
    Wallet tooSmall(500);
    bool accepted = tooSmall.spend(600);
    std::cout << "Too much: " << accepted << ' ' << tooSmall.balance() << '\n';
    Wallet negative(500);
    accepted = negative.spend(-20);
    std::cout << "Negative: " << accepted << ' ' << negative.balance() << '\n';
    Wallet normal(500);
    accepted = normal.spend(125);
    std::cout << "Paid: " << accepted << ' ' << normal.balance() << '\n';
}''',[
('Add an early rejection guard in `spend`: return `false` if `amount` is negative or exceeds `cents`. Both rejected calls must leave the balance at `500`.', '// TODO: reject an invalid amount here.', 'if (amount < 0 || amount > cents) { return false; }', ['Too much: 0 500','Negative: 0 500']),
('Subtract an accepted `amount` from `cents` after the guard. The successful payment should report `Paid: 1 375`.', '// TODO: subtract an accepted amount here.', 'cents -= amount;', ['Paid: 1 375'])])

add('read-a-const-object','Read a Const Object','Expose a read-only member function that works on const objects.',
'''A price label may be passed around for reading without giving callers permission to change it. You already know that `const` can make an object read-only. A class must also identify which member functions are safe to call on such an object.

The `const` after a member function's parameter list makes it a const member function: `int read() const`. It promises not to modify the object's ordinary data members through that call. This position matters. It is not a promise that the returned integer can never be changed; it describes access to the object on which the function is called.

Const member functions can be called on both const and non-const objects. A member function without that qualifier cannot be called on a const object, even if its body happens not to write anything. The compiler checks the declared interface rather than guessing your intent from the body.''',
'''#include <iostream>
class Label {
private:
    int code;
public:
    Label(int value) : code(value) {}
    int read() const { return code; }
};
int main() {
    const Label shelf(42);
    std::cout << shelf.read() << '\n';
}''',
'''The example prints `42`. A parameter such as `const Price& price` borrows an existing object without copying it and permits only read-only access. The supplied reporting function uses that form. Its member call is safe because `cents()` is already declared `const`; the incomplete body simply returns the wrong value. Implement the reading operation without removing the qualifier or changing stored data.''',
'''#include <iostream>
class Price {
private:
    int value;
public:
    Price(int cents) : value(cents) {}
    int cents() const { return 0; } // TODO: read value.
};
void show(const Price& price) {
    std::cout << "Price cents: " << price.cents() << '\n';
}
int main() {
    const Price label(275);
    show(label);
}''',[
('Return the stored `value` from the const member `cents()`. The supplied read-only reporting function should print `Price cents: 275`.', 'return 0;', 'return value;', ['Price cents: 275'])])

add('compose-small-objects','Compose Small Objects','Build one class from a smaller object with a clear responsibility.',
'''A delivery charge has a parcel weight and a rate. Rather than store every detail in one class, a delivery object can contain a smaller weight object. This relationship is called **composition**: one object has another object as a member. The contained object is a real part of the enclosing object, not a separate global value.

A containing constructor initializes its object members in the same initializer list used for integer members. `Sign(int number) : label(number) {}` passes `number` to the constructor of the `Label` member. That member is constructed before the outer constructor body starts.

To use a contained object's public interface, select it with its member name, then use the dot as usual. A const member function sees its contained members as read-only, so the reading functions on the smaller class should be const too. Keep the smaller class responsible for its own representation.''',
'''#include <iostream>
class Label {
private:
    int code;
public:
    Label(int value) : code(value) {}
    int read() const { return code; }
};
class Sign {
private:
    Label label;
public:
    Sign(int number) : label(number) {}
    int number() const { return label.read(); }
};
int main() {
    Sign door(18);
    std::cout << door.number() << '\n';
}''',
'''The example prints `18`. Outside code does not need direct access to `label`. In the task, `Weight` already stores a whole number of kilograms. `Delivery` should create its weight member from the supplied kilograms, then ask that member for its value when calculating the charge. Separate probes show the constructed weight and the cost calculation. Complete the initialization first; the cost calculation then uses that valid weight.''',
'''#include <iostream>
class Weight {
private:
    int kilograms;
public:
    Weight(int kg) : kilograms(kg) {}
    int kg() const { return kilograms; }
};
class Delivery {
private:
    Weight weight;
    int centsPerKg;
public:
    Delivery(int kg, int rate) : weight(0), centsPerKg(rate) {} // TODO
    int kg() const { return weight.kg(); }
    int cost() const { return 0; } // TODO: use the contained weight.
};
int main() {
    Delivery parcel(3, 80);
    std::cout << "Kilograms: " << parcel.kg() << '\n';
    std::cout << "Cost cents: " << parcel.cost() << '\n';
}''',[
('Initialize the `weight` member from the `kg` constructor argument. The weight probe should print `Kilograms: 3`.', 'weight(0)', 'weight(kg)', ['Kilograms: 3']),
('Return `weight.kg()` multiplied by `centsPerKg` from `cost()`. After task 1 the cost probe should print `Cost cents: 240`.', 'return 0;', 'return weight.kg() * centsPerKg;', ['Cost cents: 240'])])

add('share-a-class-constant','Share a Class Constant','Name a shared integer limit with a static const class member.',
'''Some information describes the type rather than an individual object. Every small meeting room might have the same seat limit. Storing that unchanging limit in every object would obscure its meaning. A static data member belongs to the class rather than to each instance.

For a whole-number constant in C++14, write `static const int` and its initializer inside the class. `static` means shared at class level; `const` means the value cannot be assigned a different number. If it is public, callers can name it as `Room::limit`. The double colon selects a name from the class, without requiring an object.

There is one C++14 detail worth keeping explicit: a static const integer initialized inside the class can still need a definition outside it when used as an object, for example when bound to a reference. The example includes that definition, without repeating the initializer. Keeping it in the same source file works for all the uses here.''',
'''#include <iostream>
class Room {
public:
    static const int limit = 12;
    bool fits(int guests) const { return guests <= limit; }
};
const int Room::limit;
int main() {
    Room sideRoom;
    std::cout << Room::limit << ' ' << sideRoom.fits(10) << '\n';
}''',
'''The example prints `12 1`. There is no mutable global counter here: the shared value is a named rule. In the task, change the class constant rather than repeating a literal in the comparison. The output displays both the configured limit and what happens at its boundary. A second task asks you to enforce the nonnegative lower bound as well.''',
'''#include <iostream>
class Box {
public:
    static const int capacity = 0; // TODO
    bool fits(int items) const { return false; } // TODO
};
const int Box::capacity;
int main() {
    Box carton;
    std::cout << "Capacity: " << Box::capacity << '\n';
    std::cout << "Fits: " << carton.fits(8) << ' ' << carton.fits(9)
              << ' ' << carton.fits(-1) << '\n';
}''',[
('Set the shared `capacity` constant to `8`. The supplied class-name access should print `Capacity: 8`.', 'capacity = 0', 'capacity = 8', ['Capacity: 8']),
('Make `fits()` return whether `items` is between zero and `capacity`, including both endpoints. The boundary probe should print `Fits: 1 0 0`.', 'return false;', 'return items >= 0 && items <= capacity;', ['Fits: 1 0 0'])])

add('copy-an-object','Copy an Object','Copy a class containing a string and observe independent values.',
'''Making a copy is different from making a reference. `Card second = first;` creates a new object. Unless you define a different copy operation, C++ copies the object's members. For ordinary values such as integers, strings, and vectors, this gives useful value behavior: changing the copied object's string or vector does not change the original's string or vector.

Compare this with `Card& alias = first;`. A reference names the existing object, so a change through the alias is a change to `first`. Neither form is automatically better. Choose a copy when you need an independent value and a reference when you intentionally need access to the existing object.

A class made only of members that already manage themselves usually needs no hand-written copying code. Do not generalize that statement to an owning raw pointer: copying a pointer copies an address, not the pointed-to object. We will deal with explicit ownership in the next section.''',
'''#include <iostream>
#include <string>
class Card {
public:
    std::string heading;
    Card(std::string text) : heading(text) {}
};
int main() {
    Card first("Workshop");
    Card second = first;
    second.heading = "Meeting";
    std::cout << first.heading << ' ' << second.heading << '\n';
}''',
'''The example prints `Workshop Meeting`. Both objects have their own string value, even though those values began equal. In the editor, the copy declaration is supplied. Implement the copied object's public rename operation. The two output lines let you check that the new title appears only on the duplicate; the original remains useful and unchanged.''',
'''#include <iostream>
#include <string>
class Notebook {
private:
    std::string title;
public:
    Notebook(std::string text) : title(text) {}
    void rename(std::string text) { /* TODO: update this title. */ }
    std::string name() const { return title; }
};
int main() {
    Notebook original("Recipes");
    Notebook copy = original;
    copy.rename("Weekend meals");
    std::cout << "Original: " << original.name() << '\n';
    std::cout << "Copy: " << copy.name() << '\n';
}''',[
('Implement `rename()` by assigning its `text` parameter to this object\'s `title`. The copy must become `Weekend meals` while the original stays `Recipes`.', '/* TODO: update this title. */', 'title = text;', ['Original: Recipes','Copy: Weekend meals'])])

add('build-a-basket','Build a Basket','Combine private storage, safe updates, and const queries in a small basket class.',
'''A basket needs to remember item prices and report a total. This practical combines the class tools you have used: private state, public operations, and read-only queries. Store prices as integer cents so addition stays a whole-number calculation.

The vector is a member of the basket. Each basket therefore owns its own sequence of prices. An empty vector is already a valid initial state, so no custom constructor is needed. A public adding function is the only entry point for new prices; it can reject negative values before they reach the private collection.

A const total function walks through the stored prices without changing them. Reading each integer by value in a range loop is sufficient. A local running total starts at zero each time the function is called; it should not be a member that accidentally accumulates the same items again across calls.''',
'''#include <iostream>
#include <vector>
class RainLog {
private:
    std::vector<int> millimeters{2, 5, 1};
public:
    int total() const {
        int sum = 0;
        for (int value : millimeters) { sum += value; }
        return sum;
    }
};
int main() {
    const RainLog week;
    std::cout << week.total() << '\n';
}''',
'''The example prints `8`. Your basket starts with no items. The supplied calls add two valid prices and try one negative price. `size()` returns the container's size type, `std::size_t`, rather than an `int`; the existing count query and output already handle that type. Complete the insertion step first, then the total. Afterward you will have a small object whose outside interface says what callers may do without exposing how the data is stored.''',
'''#include <iostream>
#include <vector>
#include <cstddef>
class Basket {
private:
    std::vector<int> prices;
public:
    void add(int cents) {
        if (cents < 0) { return; }
        // TODO: store this accepted price.
    }
    std::size_t count() const { return prices.size(); }
    int total() const { return 0; } // TODO: sum the stored prices.
};
int main() {
    Basket basket;
    basket.add(150);
    basket.add(-40);
    basket.add(225);
    std::cout << "Items: " << basket.count() << '\n';
    std::cout << "Total cents: " << basket.total() << '\n';
}''',[
('Append the accepted `cents` to `prices` in `add()`, after the supplied guard. The count should become `Items: 2`.', '// TODO: store this accepted price.', 'prices.push_back(cents);', ['Items: 2']),
('Implement `total()` with a local running total and a range loop over `prices`. Return the sum; the probe should print `Total cents: 375`.', 'int total() const { return 0; }', 'int total() const {\n        int sum = 0;\n        for (int cents : prices) { sum += cents; }\n        return sum;\n    }', ['Total cents: 375'])])

add('follow-a-scope','Follow a Scope','Distinguish a local block value from the longer-lived value outside it.',
'''Braces do more than group statements: they define a block scope. A local variable declared inside that block is available from its declaration to the end of its scope. Its automatic lifetime normally ends when execution leaves the block. An outer variable can remain alive while several shorter-lived inner variables come and go.

Use this to keep temporary calculations close to the work that needs them. A subtotal may be useful only while processing one order. You can copy its result into an outer variable before the block ends. The outer integer then stores its own value; it does not depend on the temporary variable remaining alive.

A copied value is safe here. A pointer or reference to the inner variable would be different: after the inner variable's lifetime ends, that pointer or reference must not be used to access it. Scope boundaries are therefore also boundaries you must consider when borrowing objects.''',
'''#include <iostream>
int main() {
    int saved = 0;
    {
        int temporary = 6 * 3;
        saved = temporary;
    }
    std::cout << saved << '\n';
}''',
'''The example prints `18` after the inner block has ended. The result survived because it was copied into `saved`, not because `temporary` stayed alive. In the task, `subtotal` is intentionally available only inside the block. Use its value while it exists, then inspect the outer `collected` value afterward. You need neither dynamic allocation nor a pointer for this calculation.''',
'''#include <iostream>
int main() {
    int collected = 100;
    {
        int subtotal = 3 * 75;
        // TODO: add the subtotal while it is in scope.
    }
    std::cout << "Collected cents: " << collected << '\n';
}''',[
('Inside the inner block, add `subtotal` to `collected`. The outer value should remain available afterward and print `Collected cents: 325`.', '// TODO: add the subtotal while it is in scope.', 'collected += subtotal;', ['Collected cents: 325'])])

add('observe-a-destructor','Observe a Destructor','Trace automatic destruction when a local object leaves its block.',
'''An object can have a destructor: a special member function called when the object's lifetime ends. Its name is a tilde followed by the class name, such as `~Notice()`. It takes no parameters and has no return type. You do not call it manually for an ordinary local object; leaving the block performs destruction automatically.

A destructor is often responsible for releasing a resource. Here it prints a message so you can observe exactly when destruction happens. This is a teaching trace, not a requirement to print from every destructor in real programs. Standard containers already release their own storage without needing you to write such messages.

Within one block, local objects are destroyed in reverse order of completed construction. Inner-block objects finish before execution continues after that block. The destructor body runs while the object's members are still available, so it can read the stored label used in the example.''',
'''#include <iostream>
#include <string>
class Notice {
private:
    std::string label;
public:
    Notice(std::string text) : label(text) {}
    ~Notice() { std::cout << "End " << label << '\n'; }
};
int main() {
    {
        Notice first("A");
        Notice second("B");
        std::cout << "Inside\n";
    }
    std::cout << "Outside\n";
}''',
'''The lines appear as `Inside`, `End B`, `End A`, then `Outside`. No explicit cleanup call is present in `main`. In your task, the local object's block is already arranged. Add its closing trace to the destructor and leave the other messages where they are. The order of the three lines is the evidence that the object ends at the block boundary, rather than at the end of the whole program.''',
'''#include <iostream>
class Session {
public:
    ~Session() { /* TODO: announce the end. */ }
};
int main() {
    {
        Session session;
        std::cout << "Working\n";
    }
    std::cout << "After block\n";
}''',[
('Make `~Session()` print `Session closed` followed by a newline. The complete output should be `Working`, `Session closed`, and `After block`, in that order.', '/* TODO: announce the end. */', 'std::cout << "Session closed\\n";', {'whole':'Working\nSession closed\nAfter block'})])

add('allocate-and-release','Allocate and Release','Recognize a matched raw allocation and release without using a dangling pointer.',
'''Most local values do not need manual memory management. Occasionally you will read older code that uses `new` and `delete`, so it helps to recognize the responsibility they create. `new int(9)` creates an initialized integer with dynamic storage duration and returns a pointer to it. Unlike an ordinary local integer, that allocated integer does not disappear merely because the pointer variable leaves its scope.

Someone must eventually release the allocation. For one object created with plain `new`, use `delete` on its owning pointer exactly once. Deleting destroys the object and releases its storage. It does not automatically change the pointer variable to null. Set the pointer to `nullptr` afterward if the variable remains in use, and never dereference it after deletion.

Losing the only pointer without deleting the object leaks storage. Deleting twice or reading the released object is invalid. We will not run either mistake. Arrays have a different matching allocation form; this lesson uses only one integer.''',
'''#include <iostream>
int main() {
    int* sample = new int(9);
    std::cout << *sample << '\n';
    delete sample;
    sample = nullptr;
    std::cout << (sample == nullptr) << '\n';
}''',
'''The example prints `9` and then `1`. The second line checks the pointer variable, not the destroyed integer. In the editor, the cleanup is already supplied, so even the incomplete program safely releases its allocation. Change the allocated value, not the ownership structure. The next lesson replaces this manual cleanup pattern with an object that handles it automatically; prefer that approach in new code.''',
'''#include <iostream>
int main() {
    int* seats = new int(0); // TODO: initialize the allocation.
    std::cout << "Seats: " << *seats << '\n';
    delete seats;
    seats = nullptr;
    std::cout << "Cleared: " << (seats == nullptr) << '\n';
}''',[
('Initialize the dynamically allocated integer to `24`. Retain the supplied `delete` and null assignment: output should be `Seats: 24` and `Cleared: 1`.', 'new int(0)', 'new int(24)', ['Seats: 24','Cleared: 1'])])

add('own-with-unique-ptr','Own with unique_ptr','Let a unique owner release an allocated object automatically.',
'''Manual cleanup puts a burden on every path through a function. C++ can instead tie a resource to an ordinary object's lifetime. This approach is called RAII, short for Resource Acquisition Is Initialization: an object takes responsibility for a resource when it is initialized and releases that resource during destruction.

`std::unique_ptr<T>`, from `<memory>`, is an owning pointer for an object of type `T`. It represents sole ownership: two unique pointers cannot copy-own the same object. When a nonempty unique pointer is destroyed, it deletes the object it owns. Do not also call `delete` on that object yourself.

In C++14, `std::make_unique<T>(arguments)` creates a `T` using the supplied arguments and returns a unique pointer owning it. The angle brackets name the allocated type; the parentheses provide its construction values. For a pointed-to object, `owner->member()` calls a member just as `(*owner).member()` would. For an integer, `*owner` reads the integer.''',
'''#include <iostream>
#include <memory>
int main() {
    std::unique_ptr<int> visitors = std::make_unique<int>(16);
    std::cout << *visitors << '\n';
}''',
'''The example prints `16`. At the end of `main`, the owner releases the allocation automatically. A unique pointer can also be empty, and must be checked before dereferencing. The starter uses a conditional expression to keep its probe safe even before you create an owned value. Do not allocate dynamically merely because you can: an ordinary local integer is simpler when its normal lifetime already fits the job.''',
'''#include <iostream>
#include <memory>
int main() {
    std::unique_ptr<int> reserved; // TODO: create the owned count.
    std::cout << "Reserved: " << (reserved ? *reserved : -1) << '\n';
}''',[
('Initialize `reserved` using `std::make_unique<int>(32)`. The guarded probe should print `Reserved: 32`; leave cleanup to the unique pointer.', 'std::unique_ptr<int> reserved;', 'std::unique_ptr<int> reserved = std::make_unique<int>(32);', ['Reserved: 32'])])

add('transfer-ownership','Transfer Ownership','Move a unique pointer and safely check the emptied source.',
'''Sole ownership can change hands without creating a second owner. A unique pointer cannot be copied, but it can be moved. After a successful move from one unique pointer into another, the destination owns the object and the source is empty. The object itself need not be copied.

`std::move`, declared in `<utility>`, marks an expression as eligible to supply a movable value. It does not perform the transfer by itself. The receiving type's move construction or move assignment performs that work. For `std::unique_ptr`, assigning `target = std::move(source)` transfers ownership into `target`.

The source variable still exists afterward. In this particular type, its defined moved-from state is empty, so compare it with `nullptr` or use it as a boolean before any access. Never dereference an empty unique pointer. Do not assume every moved-from type becomes empty: other library types have their own guarantees.''',
'''#include <iostream>
#include <memory>
#include <utility>
int main() {
    std::unique_ptr<int> incoming = std::make_unique<int>(11);
    std::unique_ptr<int> active = std::move(incoming);
    std::cout << (incoming == nullptr) << '\n';
    if (active) { std::cout << *active << '\n'; }
}''',
'''The example prints `1` then `11`. Destruction of the empty source does nothing; destruction of the active owner releases the integer. In the editor, both output probes are guarded or compare pointers without dereferencing them. Transfer the prepared value into the empty destination. This is one ownership operation with two visible consequences, so its task check verifies both together.''',
'''#include <iostream>
#include <memory>
#include <utility>
int main() {
    std::unique_ptr<int> prepared = std::make_unique<int>(45);
    std::unique_ptr<int> active;
    // TODO: transfer ownership into active.
    std::cout << "Source empty: " << (prepared == nullptr) << '\n';
    std::cout << "Active: " << (active ? *active : -1) << '\n';
}''',[
('Move `prepared` into `active` with `std::move`. The probes should print `Source empty: 1` and `Active: 45` without reading through the emptied source.', '// TODO: transfer ownership into active.', 'active = std::move(prepared);', ['Source empty: 1','Active: 45'])])

add('prefer-the-rule-of-zero','Prefer the Rule of Zero','Rely on string and vector members for safe cleanup and independent copies.',
'''A class that owns data does not automatically need hand-written cleanup. Strings and vectors already manage their own storage. If your class contains these members directly, their destructors run automatically when the enclosing object is destroyed.

The **rule of zero** is a design guideline: prefer classes that do not define custom destructors, copy constructors, copy assignments, move constructors, or move assignments. Compose them from members that already manage their resources correctly. Ordinary constructors and useful application operations are still welcome; “zero” refers to those special resource-management functions, not to every member function.

The compiler's generated memberwise behavior then follows the members' behavior. A class containing a string and a vector can be copied as an independent value. A class containing a unique pointer will not be copyable by default, because that member forbids copying. The rule of zero does not promise every class can be copied; it helps keep ownership consistent with the types you chose.''',
'''#include <iostream>
#include <vector>
struct Readings {
    std::vector<int> values;
};
int main() {
    Readings original{{4, 6}};
    Readings revised = original;
    revised.values.push_back(8);
    std::cout << original.values.size() << ' ' << revised.values.size() << '\n';
}''',
'''The example prints `2 3`. No destructor or custom copy operation is required. The outer braces initialize the struct, and the inner braces provide its vector values. Your `Plan` class also stores a string and vector directly. Its copied plan should gain one stop without changing the original. Implement only the application operation; do not add manual deletion or an owning raw pointer.''',
'''#include <iostream>
#include <string>
#include <vector>
#include <cstddef>
class Plan {
private:
    std::string name;
    std::vector<std::string> stops;
public:
    Plan(std::string label) : name(label), stops{"Library"} {}
    void addStop(std::string stop) { /* TODO: append a stop. */ }
    std::size_t count() const { return stops.size(); }
    std::string label() const { return name; }
};
int main() {
    Plan original("Saturday");
    Plan revised = original;
    revised.addStop("Market");
    std::cout << "Original stops: " << original.count() << '\n';
    std::cout << "Revised stops: " << revised.count() << '\n';
    std::cout << "Label: " << revised.label() << '\n';
}''',[
('Implement `addStop()` using the vector\'s `push_back`. The revised plan must have `2` stops, the original must retain `1`, and the copied label must remain `Saturday`.', '/* TODO: append a stop. */', 'stops.push_back(stop);', ['Original stops: 1','Revised stops: 2','Label: Saturday'])])

add('understand-iterators','Understand Iterators','Walk a half-open vector range without dereferencing its end iterator.',
'''An iterator represents a position in a container. It gives algorithms a common way to visit values without requiring a numeric index. For a vector, `begin()` returns an iterator to its first element. `end()` returns the position just past its last element, not the last element itself.

The pair is a **half-open range**, often written `[begin, end)`: include the first position, stop before the second. This convention makes an empty range natural—its beginning and end are equal. It also lets the same loop process one value, many values, or no values without inventing a special last index.

`auto position = values.begin();` asks the compiler to infer the iterator's type from the expression. It does not remove static typing; the inferred type is fixed for that variable. `*position` accesses the current element, `++position` advances to the next position, and `position != values.end()` checks whether there is still an element to visit. Check before dereferencing.''',
'''#include <iostream>
#include <vector>
int main() {
    std::vector<int> readings{7, 9};
    for (auto position = readings.begin(); position != readings.end(); ++position) {
        std::cout << *position << '\n';
    }
}''',
'''The example prints `7` then `9`. It never reads the past-the-end position. Changes to a vector's storage can invalidate iterators, so this loop only reads values and does not add or erase elements while walking. The task supplies the traversal structure; your change uses the current value to build a running total. A second call with an empty vector confirms that equal endpoints naturally skip the loop.''',
'''#include <iostream>
#include <vector>
int sum(const std::vector<int>& values) {
    int total = 0;
    for (auto position = values.begin(); position != values.end(); ++position) {
        // TODO: include the current element.
    }
    return total;
}
int main() {
    std::vector<int> counts{3, 6, 4};
    std::vector<int> empty;
    std::cout << "Total: " << sum(counts) << '\n';
    std::cout << "Empty: " << sum(empty) << '\n';
}''',[
('Inside `sum`\'s iterator loop, add the value at `position` to `total`. The supplied probes should print `Total: 13` and `Empty: 0`.', '// TODO: include the current element.', 'total += *position;', ['Total: 13','Empty: 0'])])

add('sort-a-range','Sort a Range','Sort an entire vector using its begin and end iterators.',
'''A standard algorithm performs a common operation over a range. `std::sort`, declared in `<algorithm>`, rearranges values into order. For integers, its default order is ascending: smaller values come before larger ones. Equal values are retained; sorting does not remove duplicates.

Supply two iterators that describe the range to sort. `std::sort(values.begin(), values.end())` includes every element because the end iterator is excluded. Passing the last element's iterator instead would leave that element outside the range. The algorithm needs a container with suitable random-access iterators, such as a vector; this does not mean every container supports `sort` in the same way.

Sorting changes the existing elements' order in place. It does not return a sorted vector. Call it as a statement, then inspect the vector. If you need to preserve the old ordering, copy the vector first and sort the copy.''',
'''#include <algorithm>
#include <iostream>
#include <vector>
int main() {
    std::vector<int> heights{14, 8, 11};
    std::sort(heights.begin(), heights.end());
    for (int height : heights) { std::cout << height << '\n'; }
}''',
'''The example prints `8`, `11`, and `14` on separate lines. The output loop only observes the result; it does not do the sorting itself. In your starter, the prices are already supplied and the printing code formats a single labeled line. Use the algorithm before that loop. Notice the repeated price in the expected result: keeping both entries is part of preserving the collection's data.''',
'''#include <algorithm>
#include <iostream>
#include <vector>
int main() {
    std::vector<int> prices{450, 120, 300, 120};
    // TODO: sort all prices.
    std::cout << "Prices:";
    for (int cents : prices) { std::cout << ' ' << cents; }
    std::cout << '\n';
}''',[
('Use `std::sort` over the complete `prices` range. The supplied output loop should print `Prices: 120 120 300 450`.', '// TODO: sort all prices.', 'std::sort(prices.begin(), prices.end());', ['Prices: 120 120 300 450'])])

add('find-and-count','Find and Count','Distinguish an iterator search result from an occurrence count.',
'''Finding a value and counting its appearances answer different questions. Both `std::find` and `std::count` come from `<algorithm>` and accept a half-open iterator range followed by the value to look for. Neither requires a vector to be sorted first.

`std::find(first, last, value)` returns an iterator to the first matching element. If no match exists, it returns the supplied `last` iterator. Compare the result with the range endpoint before using `*result`. The endpoint is a useful “not found” marker precisely because it is outside the searchable range.

`std::count(first, last, value)` returns how many elements equal the requested value. It returns a number, not an iterator. Using `auto` for that result lets the compiler select the algorithm's count type. An empty range produces no match and a count of zero.''',
'''#include <algorithm>
#include <iostream>
#include <vector>
int main() {
    std::vector<int> zones{2, 5, 2};
    auto found = std::find(zones.begin(), zones.end(), 5);
    if (found != zones.end()) { std::cout << *found << '\n'; }
    auto matches = std::count(zones.begin(), zones.end(), 2);
    std::cout << matches << '\n';
}''',
'''The example prints `5` and `2`. The search says where one matching value lives; the count says how many matches exist. Your task uses small helper functions so finding and counting can be completed independently. The search helper reports a boolean instead of exposing an iterator outside the function. Its missing-value probe confirms that an absent value is not treated as a valid position.''',
'''#include <algorithm>
#include <iostream>
#include <vector>
bool contains(const std::vector<int>& values, int wanted) {
    return false; // TODO: search and compare with end.
}
int copies(const std::vector<int>& values, int wanted) {
    return 0; // TODO: count matches in this small collection.
}
int main() {
    std::vector<int> codes{4, 7, 4, 9, 4};
    std::cout << "Found: " << contains(codes, 7) << ' ' << contains(codes, 8) << '\n';
    std::cout << "Copies: " << copies(codes, 4) << '\n';
}''',[
('Implement `contains()` with `std::find` and an endpoint comparison. The supplied searches should print `Found: 1 0`.', 'return false;', 'return std::find(values.begin(), values.end(), wanted) != values.end();', ['Found: 1 0']),
('Implement `copies()` with `std::count`. Convert its result to `int` with `static_cast<int>` for this small fixture. The probe should print `Copies: 3`.', 'return 0;', 'return static_cast<int>(std::count(values.begin(), values.end(), wanted));', ['Copies: 3'])])

add('write-a-lambda','Write a Lambda','Pass a small boolean function to count_if.',
'''Sometimes an algorithm needs a rule rather than a particular value. To count only long appointments, you need to test each duration. `std::count_if` takes a range and a callable rule. It calls that rule on each element and counts the elements for which the result is true. Such a true-or-false rule is called a **predicate**.

A lambda is a small function you can write at the place where it is needed. Read `[](int minutes) { return minutes > 30; }` in pieces: `[]` is the capture list, empty here because no surrounding variables are needed; `(int minutes)` declares one parameter; the braces contain the function body. The compiler infers the boolean return type from the comparison.

The algorithm supplies each element as the argument. You do not call the lambda yourself inside the algorithm call. A parameter passed by value is a local copy, which is enough for reading integers. Returning true means “count this element”; it does not mean the algorithm should stop.''',
'''#include <algorithm>
#include <iostream>
#include <vector>
int main() {
    std::vector<int> minutes{20, 45, 35};
    auto longVisits = std::count_if(minutes.begin(), minutes.end(),
        [](int duration) { return duration > 30; });
    std::cout << longVisits << '\n';
}''',
'''The example prints `2`. The predicate distinguishes `count_if` from `count`, which checks equality with one supplied value. In the editor, the call, range, and Console probe are ready. Write only the rule inside the lambda. Use the inclusive comparison requested by the task so the boundary value is included, while the smaller values remain uncounted.''',
'''#include <algorithm>
#include <iostream>
#include <vector>
int main() {
    std::vector<int> pages{40, 120, 200, 80, 150};
    auto substantial = std::count_if(pages.begin(), pages.end(),
        [](int count) { return false; }); // TODO: choose qualifying counts.
    std::cout << "Long books: " << substantial << '\n';
}''',[
('Make the lambda return whether its `count` parameter is at least `120`. The supplied algorithm should print `Long books: 3`.', 'return false;', 'return count >= 120;', ['Long books: 3'])])

add('capture-a-value','Capture a Value','Give a lambda its own copy of a surrounding threshold.',
'''A rule often depends on a local setting. A lambda's parameters receive values from its caller, while its capture list controls access to surrounding local variables. With `[limit]`, the lambda stores a copy of `limit` when the lambda is created. That copied value is available in its body whenever the lambda is called.

This is **capture by value**. Changing the original local variable later does not update the stored copy. The capture therefore records the setting at creation time. By contrast, `[&limit]` borrows the original variable by reference, so its value can be observed as it changes, but the original must remain alive whenever the lambda uses it. This lesson uses value capture to avoid that lifetime dependency.

A lambda can be stored in an `auto` variable because the compiler knows its generated type. You can then call it like a function or pass it to an algorithm. Each element still arrives through the lambda parameter; the captured threshold is a separate part of the rule.''',
'''#include <iostream>
int main() {
    int minimum = 10;
    auto qualifies = [minimum](int value) { return value >= minimum; };
    minimum = 20;
    std::cout << qualifies(12) << '\n';
}''',
'''The example prints `1`: the rule kept the earlier threshold of `10`. In the editor, create the rule from the initial limit, then let the supplied code change the outer variable. The expected count intentionally reflects the original setting. Capture the named variable explicitly rather than using a broad default capture; this makes the rule's dependency visible to a reader.''',
'''#include <algorithm>
#include <iostream>
#include <vector>
int main() {
    int limit = 15;
    auto affordable = [](int price) { return false; }; // TODO
    limit = 25;
    std::vector<int> prices{10, 15, 20, 30};
    auto count = std::count_if(prices.begin(), prices.end(), affordable);
    std::cout << "Affordable: " << count << '\n';
    std::cout << "Current limit: " << limit << '\n';
}''',[
('Define `affordable` with `[limit]` capture by value and return whether `price <= limit`. It should retain the original limit and print `Affordable: 2` while the outer value prints `Current limit: 25`.', '[](int price) { return false; }', '[limit](int price) { return price <= limit; }', ['Affordable: 2','Current limit: 25'])])

add('accumulate-a-total','Accumulate a Total','Reduce a range to a total using an explicit starting value.',
'''A running-total loop combines many values into one result. `std::accumulate` provides that pattern as a standard function from `<numeric>`. Supply the first iterator, the past-the-end iterator, and an initial value. The default operation adds each element to the running result in range order.

The initial value is part of the calculation, not just a placeholder. Starting with zero gives an ordinary sum. Starting with a delivery fee includes that fee before adding item prices. An empty range returns the initial value unchanged because there are no elements to add.

The type of that initial value also determines the running result's type. An integer `0` selects integer accumulation; a floating-point `0.0` selects floating-point accumulation. Here every amount is a small whole number of cents, so an `int` initial value is appropriate. For large values, you would need to choose a type and bounds that can hold the total.''',
'''#include <iostream>
#include <numeric>
#include <vector>
int main() {
    std::vector<int> lengths{5, 8, 2};
    int total = std::accumulate(lengths.begin(), lengths.end(), 1);
    std::cout << total << '\n';
}''',
'''The example prints `16`: the initial extra unit is included once, followed by all three lengths. The function reads the range and returns the total; it does not change the stored elements. Your helper receives a starting fee as a parameter. Use that parameter in the algorithm call so the same helper handles both a basket of items and an empty basket correctly.''',
'''#include <iostream>
#include <numeric>
#include <vector>
int payable(const std::vector<int>& prices, int fee) {
    return 0; // TODO: accumulate from the supplied fee.
}
int main() {
    std::vector<int> items{125, 250, 75};
    std::vector<int> empty;
    std::cout << "Payable cents: " << payable(items, 50) << '\n';
    std::cout << "Empty cents: " << payable(empty, 50) << '\n';
}''',[
('Return `std::accumulate` over `prices`, starting with `fee`. The supplied calls should produce `Payable cents: 500` and `Empty cents: 50`.', 'return 0;', 'return std::accumulate(prices.begin(), prices.end(), fee);', ['Payable cents: 500','Empty cents: 50'])])

add('look-up-with-map','Look Up with map','Read a key-value entry without inserting a missing key.',
'''A vector works well when you need a sequence. A map is useful when you want to associate a unique key with a value, such as a product name with a stock count. `std::map<std::string, int>` from `<map>` stores string keys paired with integer values. Its usual iteration order follows sorted keys, not insertion order.

The initializer `{{"pens", 8}, {"cards", 5}}` is a list of entries. Each inner pair supplies one key and its associated value. A map has at most one entry for each key. Assigning with `stock["pens"] = 9` updates that key, but using brackets with a missing key inserts a new entry with a default value first. Brackets are therefore not a read-only missing-key check.

Use `find(key)` to look up without insertion. It returns an iterator or `end()` when absent. At a valid iterator, `position->first` is the key and `position->second` is the mapped value. The arrow accesses a member through the iterator, much like it does through a pointer.''',
'''#include <iostream>
#include <map>
#include <string>
int main() {
    std::map<std::string, int> stock{{"pens", 8}, {"cards", 5}};
    auto position = stock.find("cards");
    if (position != stock.end()) { std::cout << position->second << '\n'; }
}''',
'''The example prints `5`. Check the iterator before accessing `second`. Your helper takes a const reference to the map, which expresses that a lookup must not change the inventory. Return zero for an absent key according to this helper's chosen policy. Zero can also be a real stored stock count, so this interface deliberately reports quantity, not whether the key exists.''',
'''#include <iostream>
#include <map>
#include <string>
int quantity(const std::map<std::string, int>& stock, const std::string& item) {
    auto position = stock.find(item);
    if (position == stock.end()) { return 0; }
    return -1; // TODO: read the mapped quantity.
}
int main() {
    const std::map<std::string, int> stock{{"cups", 12}, {"plates", 20}};
    std::cout << "Cups: " << quantity(stock, "cups") << '\n';
    std::cout << "Napkins: " << quantity(stock, "napkins") << '\n';
    std::cout << "Keys: " << stock.size() << '\n';
}''',[
('After the supplied missing-key guard, return `position->second`. The probes should report `Cups: 12`, `Napkins: 0`, and the unchanged `Keys: 2`.', 'return -1;', 'return position->second;', ['Cups: 12','Napkins: 0','Keys: 2'])])

add('keep-unique-values','Keep Unique Values','Use a set to keep one occurrence of each value.',
'''A map associates keys with values. A set keeps only keys, with no separate mapped value. Use `std::set<T>` from `<set>` when you want a collection of distinct values. Inserting a value that is already present does not add another copy.

A set's default iteration order is sorted by its values. This is different from a vector, which preserves the sequence you build unless you rearrange it. A set is therefore suitable for a unique sorted list of labels, but not for a queue where arrival order matters or a log where repeated events must be preserved.

`insert(value)` attempts to add a value, `size()` reports how many distinct values are stored, and `count(value)` returns either zero or one. It cannot return two for an ordinary set because duplicates are not stored. You can traverse a set with a range loop just as you traversed a vector; each loop value is an element, not a key-value pair.''',
'''#include <iostream>
#include <set>
#include <string>
int main() {
    std::set<std::string> colors;
    colors.insert("blue");
    colors.insert("amber");
    colors.insert("blue");
    for (std::string color : colors) { std::cout << color << '\n'; }
}''',
'''The example prints `amber` and `blue`. There is one blue entry even though insertion was attempted twice. In the task, the source vector intentionally contains a duplicate destination. Keep the source unchanged and build a set from its values. The supplied output checks both the distinct count and the sorted names, so you can see which information the set preserves and which repetition it discards.''',
'''#include <iostream>
#include <set>
#include <string>
#include <vector>
int main() {
    std::vector<std::string> requests{"Park", "Hall", "Park", "Library"};
    std::set<std::string> destinations;
    for (std::string place : requests) {
        // TODO: insert this destination.
    }
    std::cout << "Distinct: " << destinations.size() << '\n';
    std::cout << "Destinations:";
    for (std::string place : destinations) { std::cout << ' ' << place; }
    std::cout << '\n';
}''',[
('Insert each `place` into `destinations` inside the supplied loop. The result should contain three unique names and print `Destinations: Hall Library Park`.', '// TODO: insert this destination.', 'destinations.insert(place);', ['Distinct: 3','Destinations: Hall Library Park'])])

add('stack-and-queue','Use a Stack and a Queue','Choose last-in-first-out or first-in-first-out removal.',
'''Some collections restrict how you access values because the order of work matters. A stack works like a pile of trays: the last value pushed is the first one available to remove. This is last-in-first-out, or LIFO. `std::stack<T>` is declared in `<stack>`; use `push(value)`, `top()`, and `pop()`.

A queue works like a line at a desk: the first value pushed is the first one available to remove. This is first-in-first-out, or FIFO. `std::queue<T>` is declared in `<queue>`; use `push(value)`, `front()`, and `pop()`.

For both types, reading and removing are separate operations. `top()` or `front()` reads the next value without removing it. `pop()` removes that value and returns no value. Call `empty()` before reading or removing if the collection might have no elements. After removal, the next read refers to a different item, provided one remains.''',
'''#include <iostream>
#include <stack>
#include <queue>
int main() {
    std::stack<int> trays;
    trays.push(10);
    trays.push(20);
    std::queue<int> tickets;
    tickets.push(10);
    tickets.push(20);
    std::cout << trays.top() << ' ' << tickets.front() << '\n';
}''',
'''The example prints `20 10`: identical insertions lead to different next values. These types are container adapters, providing a restricted interface over underlying storage. The starter already guards its reads, so an empty result prints a safe marker instead of attempting invalid access. Remove one item from each prepared collection and let the probes show what remains next.''',
'''#include <iostream>
#include <stack>
#include <queue>
int main() {
    std::stack<int> undo;
    undo.push(3);
    undo.push(7);
    // TODO: remove the newest undo item.
    std::cout << "Undo next: " << (undo.empty() ? -1 : undo.top()) << '\n';
    std::queue<int> waiting;
    waiting.push(3);
    waiting.push(7);
    // TODO: remove the oldest waiting item.
    std::cout << "Waiting next: " << (waiting.empty() ? -1 : waiting.front()) << '\n';
}''',[
('Call `pop()` on the nonempty `undo` stack to remove its newest item. Its next value should print `Undo next: 3`.', '// TODO: remove the newest undo item.', 'undo.pop();', ['Undo next: 3']),
('Call `pop()` on the nonempty `waiting` queue to remove its oldest item. Its next value should print `Waiting next: 7`.', '// TODO: remove the oldest waiting item.', 'waiting.pop();', ['Waiting next: 7'])])

add('organize-a-packing-list','Organize a Packing List','Combine sorting, a predicate, and a unique-name set in a packing summary.',
'''A packing list has several useful views. You may want weights in ascending order, the number of heavy parcels, and a sorted list of distinct destinations. These are related questions, but each calls for a different tool. A vector preserves all weight entries, `count_if` counts values satisfying a rule, and a set removes repeated destination names.

This practical keeps those responsibilities in separate helpers. The sorting helper receives its vector by value so it can reorder a copy and return that copy. The counting helper receives a const reference because it only reads. The destination helper returns a new set built from the supplied name sequence. Choosing parameters this way makes the intended mutations visible.

Use the full half-open range whenever an algorithm should examine every element. The last element still matters even though the end iterator itself is never dereferenced. For the heavy-parcel rule, include the stated boundary weight. Equal weights remain separate parcels; only duplicate destination names are removed.''',
'''#include <iostream>
#include <set>
#include <string>
#include <vector>
std::set<std::string> uniqueRooms(const std::vector<std::string>& names) {
    std::set<std::string> rooms;
    for (std::string name : names) { rooms.insert(name); }
    return rooms;
}
int main() {
    for (std::string room : uniqueRooms({"Studio", "Office", "Studio"})) {
        std::cout << room << '\n';
    }
}''',
'''The example prints `Office` and `Studio`. The braced list supplied to `uniqueRooms` constructs the vector argument from those strings. Your packing probes use separately supplied fixtures so each helper can be completed and checked independently. Leave the formatting in `main` intact. Completing this report brings together range-based algorithms and container choice without manual memory management.''',
'''#include <algorithm>
#include <iostream>
#include <set>
#include <string>
#include <vector>
std::vector<int> ordered(std::vector<int> weights) {
    // TODO: sort the copy.
    return weights;
}
int heavyCount(const std::vector<int>& weights) {
    return 0; // TODO: count weights of at least 5 kg.
}
std::set<std::string> destinations(const std::vector<std::string>& names) {
    std::set<std::string> result;
    for (std::string name : names) {
        // TODO: keep each distinct name.
    }
    return result;
}
int main() {
    std::vector<int> weights{7, 2, 5, 2};
    std::cout << "Weights:";
    for (int kg : ordered(weights)) { std::cout << ' ' << kg; }
    std::cout << '\n';
    std::cout << "Heavy parcels: " << heavyCount(weights) << '\n';
    std::cout << "Destinations:";
    for (std::string name : destinations({"West", "East", "West"})) {
        std::cout << ' ' << name;
    }
    std::cout << '\n';
}''',[
('Sort the copied vector in `ordered()` with `std::sort`. The first probe should print `Weights: 2 2 5 7`.', '// TODO: sort the copy.', 'std::sort(weights.begin(), weights.end());', ['Weights: 2 2 5 7']),
('Implement `heavyCount()` using `std::count_if` and a lambda that accepts weights of at least `5` kg. Convert the small count to `int`; the probe should print `Heavy parcels: 2`.', 'return 0;', 'return static_cast<int>(std::count_if(weights.begin(), weights.end(),\n        [](int kg) { return kg >= 5; }));', ['Heavy parcels: 2']),
('Insert each `name` into `result` inside `destinations()`. The final probe should print `Destinations: East West`.', '// TODO: keep each distinct name.', 'result.insert(name);', ['Destinations: East West'])])

add('grant-a-friend-access','Grant a Friend Access','Give one named non-member function narrow access to private state.',
'''Private data keeps the rest of a program from bypassing an object's rules. Normally, public member functions are the right way to offer useful operations. Occasionally a tightly related non-member function needs direct access to the representation. A class can grant that specific function access with a `friend` declaration.

A friend function is not a member function. Call it as `readCode(label)`, not `label.readCode()`. Write its declaration inside the class with the word `friend`, then define the ordinary function outside the class. The class controls which function receives this permission; outside code cannot simply declare itself trusted.

Friend access is powerful: it permits access to private members, so a function that changes them must preserve the same invariants as the class's own methods. Do not use friendship as a shortcut for making every field public. A const reference parameter is a useful limit for a read-only helper: it borrows an object without copying it and cannot modify its ordinary members through that parameter.''',
r'''#include <iostream>
class Label {
private:
    int code;
public:
    Label(int value) : code(value) {}
    friend int readCode(const Label& label);
};
int readCode(const Label& label) { return label.code; }
int main() {
    const Label label(17);
    std::cout << readCode(label) << '\n';
}''',
'''The example prints `17`. Only the named helper gains this permission; unrelated functions still cannot read `code` directly. The editor already declares a read-only friend that combines two private counts for a report. Implement its calculation without adding public fields or mutating the object. This small example teaches the mechanism, not a default design: a normal const member query would often be preferable when no external helper is needed.''',
r'''#include <iostream>
class Attendance {
private:
    int adults;
    int children;
public:
    Attendance(int grownups, int younger) : adults(grownups), children(younger) {}
    friend int headcount(const Attendance& attendance);
};
int headcount(const Attendance& attendance) {
    return 0; // TODO: read the two private counts.
}
int main() {
    const Attendance group(12, 7);
    std::cout << "Headcount: " << headcount(group) << '\n';
}''',[
('Implement the declared friend `headcount()` by returning `attendance.adults + attendance.children`. Leave both fields private and the parameter read-only. The probe should print `Headcount: 19`.', 'return 0;', 'return attendance.adults + attendance.children;', ['Headcount: 19'])])

add('work-at-both-ends','Work at Both Ends','Add values to the front and back of a deque.',
'''A vector is a convenient growable sequence when most additions happen at its back. A deque, pronounced “deck” and short for double-ended queue, is designed for efficient insertion and removal at both ends. `std::deque<T>` is declared in `<deque>`.

Use `push_front(value)` to place a value before the current first element and `push_back(value)` to place one after the current last element. A deque keeps the resulting sequence; unlike a set, it neither sorts values nor removes duplicates. You can read it with a range loop or a valid numeric index, but its storage is not one contiguous array like a vector's.

`front()` and `back()` read the end values without removing them. `pop_front()` and `pop_back()` remove values and return nothing. Check `empty()` before reading or removing when there might be no elements. Adding to either end is valid even when the deque starts empty. Do not keep using a saved iterator across edits that may invalidate it; finish the changes before starting this lesson's traversal.''',
r'''#include <deque>
#include <iostream>
int main() {
    std::deque<int> stops{20, 30};
    stops.push_front(10);
    stops.push_back(40);
    for (int stop : stops) { std::cout << stop << '\n'; }
}''',
'''The example prints `10`, `20`, `30`, and `40`. Neither insertion overwrites an existing value. Your work list begins with two ordinary jobs. Add an urgent job before them and a closing job after them. The supplied probes inspect each end independently, so completing the front insertion does not require completing the back insertion first.''',
r'''#include <deque>
#include <iostream>
#include <string>
int main() {
    std::deque<std::string> jobs{"Sort", "Pack"};
    // TODO: put the urgent job first.
    // TODO: put the closing job last.
    std::cout << "First: " << jobs.front() << '\n';
    std::cout << "Last: " << jobs.back() << '\n';
}''',[
('Use `push_front` to add `"Inspect"` before the existing jobs. The first probe should print `First: Inspect`.', '// TODO: put the urgent job first.', 'jobs.push_front("Inspect");', ['First: Inspect']),
('Use `push_back` to add `"Label"` after the existing jobs. The last probe should print `Last: Label`.', '// TODO: put the closing job last.', 'jobs.push_back("Label");', ['Last: Label'])])

add('insert-in-a-list','Insert in a List','Insert before a known list position without numeric indexing.',
'''A linked list stores a sequence as separate nodes connected to their neighbors. `std::list<T>`, from `<list>`, provides this structure. It can insert before a known iterator position without shifting the other elements as a vector insertion may need to do. Finding that position still takes work; a list does not make every operation faster.

List iterators can move forward with `++` and backward with `--` when a valid previous position exists. They do not support jumping with `position + 2`, and a list has no numeric `operator[]`. To reach a position, walk from an endpoint or use an algorithm such as `std::find`. The familiar `begin()` and `end()` still describe a half-open range.

`items.insert(position, value)` inserts a new element immediately before `position` and returns an iterator to the inserted element. Inserting does not invalidate iterators to the existing list elements. You may ignore the returned iterator if you do not need it. Inserting before `end()` appends, and does not require dereferencing that past-the-end position.''',
r'''#include <iostream>
#include <list>
int main() {
    std::list<int> stations{10, 30};
    auto position = stations.begin();
    ++position;
    stations.insert(position, 20);
    for (int station : stations) { std::cout << station << '\n'; }
}''',
'''The example prints `10`, `20`, and `30`. The iterator originally pointing to `30` still points to that element after insertion. Your starter finds a named step and guards the missing case. Insert only when that step exists. Keep the supplied traversal after the change so the Console shows the actual sequence rather than just the inserted value.''',
r'''#include <algorithm>
#include <iostream>
#include <list>
#include <string>
int main() {
    std::list<std::string> steps{"Prepare", "Serve"};
    auto position = std::find(steps.begin(), steps.end(), "Serve");
    if (position != steps.end()) {
        // TODO: insert the missing step before Serve.
    }
    std::cout << "Steps:";
    for (std::string step : steps) { std::cout << ' ' << step; }
    std::cout << '\n';
}''',[
('Inside the supplied guard, insert `"Cook"` before `position`. The sequence should print `Steps: Prepare Cook Serve`.', '// TODO: insert the missing step before Serve.', 'steps.insert(position, "Cook");', ['Steps: Prepare Cook Serve'])])

QUIZZES={
10:[
('Which member function can be called on a const object?', ['A function declared with const after its parameter list','Every function whose return type is int','Only the constructor'], 'a','The trailing const qualifier promises read-only access to the object through that call.'),
('What does this complete program print?\n\n```cpp\n#include <iostream>\nclass Count {\n    int value;\npublic:\n    Count(int start) : value(start) {}\n    int read() const { return value; }\n};\nint main() {\n    const Count counter(6);\n    std::cout << counter.read() << \'\\n\';\n}\n```',['0','6','The program has no initialized value'], 'b','The constructor initializes the member from the supplied argument before its empty body runs.'),
('A wallet promises a nonnegative balance. What should a spending operation do when an amount is larger than the balance?', ['Subtract anyway and report success','Return failure without changing the balance','Delete the wallet'], 'b','Checking before mutation preserves the invariant and lets the caller handle failure.'),
('What does this complete program print?\n\n```cpp\n#include <iostream>\n#include <vector>\nstruct Basket { std::vector<int> prices; };\nint main() {\n    Basket original{{10, 20}};\n    Basket copy = original;\n    copy.prices.push_back(30);\n    std::cout << original.prices.size() << \' \' << copy.prices.size() << \'\\n\';\n}\n```',['3 3','2 2','2 3'], 'c','Copying the vector member creates an independent vector value; appending to the copy does not append to the original.')],
11:[
('What does this complete program print, in order?\n\n```cpp\n#include <iostream>\nclass Mark {\npublic:\n    ~Mark() { std::cout << "Done\\n"; }\n};\nint main() {\n    {\n        Mark mark;\n        std::cout << "Inside\\n";\n    }\n    std::cout << "Outside\\n";\n}\n```',['Done, Inside, Outside','Inside, Outside, Done','Inside, Done, Outside'], 'c','The local object is destroyed when its inner block ends, before the statement following that block.'),
('For one integer created by `int* p = new int(4);`, which sequence safely releases it and clears that pointer variable?', ['delete p; p = nullptr;','p = nullptr; delete p;','delete p; std::cout << *p;'], 'a','Delete the owned allocation before losing its pointer, then clear the pointer without dereferencing released storage.'),
('What does this complete program print?\n\n```cpp\n#include <iostream>\n#include <memory>\n#include <utility>\nint main() {\n    auto first = std::make_unique<int>(8);\n    auto second = std::move(first);\n    std::cout << (first == nullptr) << \' \' << *second << \'\\n\';\n}\n```',['0 8','1 8','1 0'], 'b','Moving a unique pointer transfers ownership and leaves its source empty; the destination still owns the integer 8.'),
('A class directly contains a string and a vector, and needs their ordinary value behavior. Which design follows the rule of zero?', ['Write a destructor that manually deletes the members','Replace the members with owning raw pointers','Let those members manage their own storage without custom cleanup or copy operations'], 'c','String and vector members already clean up and copy correctly, so the enclosing class can rely on their behavior.')],
12:[
('For a vector named `values`, what does the range `[values.begin(), values.end())` include?', ['Every element but not the past-the-end position','The past-the-end position as its last element','Only the first element'], 'a','The first iterator is included and the second is excluded; for an empty vector they are equal.'),
('What does this complete program print?\n\n```cpp\n#include <iostream>\nint main() {\n    int limit = 4;\n    auto allowed = [limit](int n) { return n <= limit; };\n    limit = 9;\n    std::cout << allowed(6) << \'\\n\';\n}\n```',['1','0','9'], 'b','Value capture stores the earlier limit of 4. Six is not at most four, so the boolean result prints as zero.'),
('A read-only map lookup must not insert an absent key. Which approach fits?', ['Use map[key] without checking','Insert the key before reading','Call find(key), compare with end(), then read second only when found'], 'c','find does not insert; the endpoint check prevents access through a missing-result iterator.'),
('What does this complete program print?\n\n```cpp\n#include <iostream>\n#include <stack>\n#include <queue>\nint main() {\n    std::stack<int> s;\n    std::queue<int> q;\n    s.push(5); s.push(9);\n    q.push(5); q.push(9);\n    std::cout << s.top() << \' \' << q.front() << \'\\n\';\n}\n```',['5 9','9 5','9 9'], 'b','A stack exposes the latest pushed value; a queue exposes the earliest pushed value.')]
}

def write_new(path,text):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists(): raise RuntimeError('Refusing overwrite '+str(path))
    path.write_text(text)

if __name__=='__main__':
    inventory=json.loads((ROOT/'.authoring/inventory.json').read_text())
    mapping={l['slug']:(m,l) for m in inventory if m['order'] in (10,11,12) for l in m['lessons']}
    assert set(mapping)=={d['slug'] for d in DATA}
    for d in DATA:
        m,l=mapping[d['slug']]; path=ROOT/m['directory']/l['directory']; d['path']=str(path.relative_to(ROOT))
        meta={'title':d['title'],'slug':d['slug'],'order':l['order'],'language':'cpp','runtime':'pyodide','lesson_type':'coding','summary':d['summary'],'seo_title':d['title']+' | C++ Programming','seo_description':d['summary'],'seo_keywords':['C++14',m['title'],d['title']]}
        # JSON scalars and lists are valid YAML values.
        front='---\n'+'\n'.join(k+': '+json.dumps(v) for k,v in meta.items())+'\n---\n\n'
        body=clean(d['prose'])+'\n```cpp\n'+clean(d['example'])+'```\n\n'+clean(d['after'])+'\n## Your Tasks\n\n'
        body+='\n'.join(str(i)+'. '+step[0] for i,step in enumerate(d['steps'],1))
        body+='\n\nEdit **main.cpp**, then press **Run** to inspect the Console. Press **Submit** to check your work. Keep the supplied probes in place.\n'
        write_new(path/'lesson.md',front+body)
        starter=clean(d['starter']); solution=starter
        tests=[]
        for i,(task,old,new,expected) in enumerate(d['steps'],1):
            assert solution.count(old)==1,(d['slug'],old)
            solution=solution.replace(old,new)
            test='test('+json.dumps('Task '+str(i)+': '+task.split('.')[0])+', () => {\n'
            if isinstance(expected,dict):
                test+='  assert.equal(OUTPUT.trim(), '+json.dumps(expected['whole'])+');\n'
            else:
                for line in expected: test+='  assert.equal(OUTPUT.trim().split(/\\r?\\n/).includes('+json.dumps(line)+'), true, '+json.dumps('Expected complete line: '+line)+');\n'
            tests.append(test+'});\n')
        write_new(path/'main.cpp',starter)
        write_new(path/'solution/main.cpp',solution)
        write_new(path/'files.yaml','files:\n  - path: main.cpp\n')
        write_new(path/'test.js','\n'.join(tests))
    for m in inventory:
        if m['order'] not in QUIZZES: continue
        path=ROOT/m['directory']/'quiz'
        write_new(path/'index.yaml','title: '+json.dumps(m['title']+' Quiz')+'\n')
        for i,(question,choices,correct,explanation) in enumerate(QUIZZES[m['order']],1):
            front='---\ntype: single_choice\noptions:\n'
            for ident,text in zip('abc',choices): front+='  - id: '+ident+'\n    text: '+json.dumps(text)+'\n'
            front+='correct: '+json.dumps(correct)+'\nexplanation: '+json.dumps(explanation)+'\n---\n\n'
            write_new(path/('q%02d.md'%i),front+question+'\n')
    REPORT.mkdir(parents=True,exist_ok=True)
    write_new(REPORT/'authoring-data.json',json.dumps(DATA,indent=2))
    print('Created',len(DATA),'coding lessons and',sum(map(len,QUIZZES.values())),'quiz questions.')
