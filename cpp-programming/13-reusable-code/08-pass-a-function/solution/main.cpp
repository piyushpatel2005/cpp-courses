#include <iostream>
int addThree(int value) { return value + 3; }
int doubleValue(int value) { return value * 2; }
using Transform = int (*)(int);
int apply(int value, Transform operation) {
    if (operation == nullptr) return value;
    return operation(value);
}
int main() {
    std::cout << "Applied: " << apply(4, addThree) << '\n';
    Transform selected = doubleValue;
    std::cout << "Selected: " << selected(6) << '\n';
    std::cout << "No callback: " << apply(4, nullptr) << '\n';
}
