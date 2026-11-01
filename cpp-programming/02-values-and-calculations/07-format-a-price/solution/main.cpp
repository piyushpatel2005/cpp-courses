#include <iostream>
#include <iomanip>

int main() {
    int cents = 450;
    double dollars = static_cast<double>(cents) / 100;
    std::cout << std::fixed << std::setprecision(2);
    std::cout << "Price: $" << dollars << "\n";
    return 0;
}
