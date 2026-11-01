#include <iostream>
int addThree(int value) { return value + 3; }
int doubleValue(int value) { return value * 2; }
using Transform = int (*)(int);
int apply(int value, Transform operation) {
    if (operation == nullptr) return value;
    // TODO (Task 1): Replace this temporary return with the callback result; keep the null guard.
    return value;
}
int main() {
    std::cout << "Applied: " << apply(4, addThree) << '\n';
    // TODO (Task 2): Replace the selected function name with doubleValue; do not call it here.
    Transform selected = addThree;
    std::cout << "Selected: " << selected(6) << '\n';
    std::cout << "No callback: " << apply(4, nullptr) << '\n';
}
