#include <iostream>

int totalCents(int quantity, int unitCents) {
    return quantity * unitCents;
}

int main() {
    std::cout << "Three: " << totalCents(3, 125) << '\n';
    std::cout << "Five: " << totalCents(5, 125) << '\n';
    return 0;
}
