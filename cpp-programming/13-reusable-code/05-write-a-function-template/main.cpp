#include <iostream>
template <typename T>
T larger(T a, T b) {
    // TODO (Task 1): Replace this temporary return with a comparison that selects the larger argument.
    return a;
}
int main() {
    std::cout << "Integer: " << larger(3, 9) << '\n';
    std::cout << "Decimal: " << larger(1.5, 2.5) << '\n';
    std::cout << "Reversed integer: " << larger(9, 3) << '\n';
    std::cout << "Reversed decimal: " << larger(2.5, 1.5) << '\n';
    std::cout << "Equal: " << larger(4, 4) << '\n';
}
