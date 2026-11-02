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
    void lend() {
        // TODO (Task 1): Call record on this desk's loans member here.
    }
    int total() const {
        // TODO (Task 2): Replace the temporary return with the loans member's total.
        return -1;
    }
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
