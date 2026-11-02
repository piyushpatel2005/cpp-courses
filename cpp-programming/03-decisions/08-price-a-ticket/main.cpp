#include <iostream>
#include <iomanip>

int main() {
    int age = 16;
    bool member = true;
    int baseCents = 0;
    // TODO (Task 1): Add the age-based if/else here to assign baseCents.
    // TODO (Task 2): Replace the temporary discount with the membership conditional expression.
    int discountCents = 0;
    // TODO (Task 3): Replace the temporary final price with base cents minus discount cents.
    int finalCents = 0;
    std::cout << "Base cents: " << baseCents << "\n";
    std::cout << "Discount cents: " << discountCents << "\n";
    std::cout << std::fixed << std::setprecision(2);
    std::cout << "Ticket: $" << static_cast<double>(finalCents) / 100 << "\n";
    return 0;
}
