#include <iostream>
#include <iomanip>

int main() {
    int age = 16;
    bool member = true;
    int baseCents = 0;
    if (age < 18) {
        baseCents = 600;
    } else {
        baseCents = 1000;
    }
    int discountCents = member ? 100 : 0;
    int finalCents = baseCents - discountCents;
    std::cout << "Base cents: " << baseCents << "\n";
    std::cout << "Discount cents: " << discountCents << "\n";
    std::cout << std::fixed << std::setprecision(2);
    std::cout << "Ticket: $" << static_cast<double>(finalCents) / 100 << "\n";
    return 0;
}
