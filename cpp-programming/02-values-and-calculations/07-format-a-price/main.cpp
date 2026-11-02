#include <iostream>
#include <iomanip>

int main() {
    int cents = 450;
    double dollars = static_cast<double>(cents) / 100;
    // TODO (Task 1): Set fixed two-decimal formatting here before the price is printed.
    std::cout << "Price: $" << dollars << "\n";
    return 0;
}
