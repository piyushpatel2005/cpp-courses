#include <iostream>
class LoanCounter {
    int count = 0;
public:
    void record() { ++count; }
    int total() const { return count; }
};
class LibraryDesk {
    LoanCounter loans;
public:
    void lend() { loans.record(); }
    int total() const { return loans.total(); }
    int inspect() const { return loans.total(); }
};
int main() {
    LibraryDesk desk;
    desk.lend();
    desk.lend();
    std::cout << "Recorded: " << desk.inspect() << '\n';
    LibraryDesk emptyDesk;
    std::cout << "Empty total: " << emptyDesk.total() << '\n';
}
