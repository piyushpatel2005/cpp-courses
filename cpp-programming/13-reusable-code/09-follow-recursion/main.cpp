#include <iostream>
int boxesFor(int links) {
    if (links <= 0) return 0;
    // TODO (Task 1): Replace this temporary return with one box plus a call for one fewer link.
    return 0;
}
int main() {
    std::cout << "Boxes: " << boxesFor(4) << '\n';
    std::cout << "Empty chain: " << boxesFor(0) << '\n';
}
