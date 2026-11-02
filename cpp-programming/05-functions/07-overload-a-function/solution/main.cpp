#include <iostream>

int doubleAmount(int amount) {
    return amount * 2;
}

double doubleAmount(double amount) {
    return amount * 2;
}

int main() {
    std::cout << "Whole: " << doubleAmount(7) << '\n';
    std::cout << "Decimal: " << doubleAmount(2.25) << '\n';
    return 0;
}
