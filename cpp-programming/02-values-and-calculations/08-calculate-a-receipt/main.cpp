#include <iostream>
#include <iomanip>

int main() {
    int quantity = 3;
    int unitCents = 275;
    int deliveryCents = 125;
    // TODO (Task 1): Replace the temporary subtotal with the notebook-cost calculation.
    int subtotalCents = 0;
    // TODO (Task 2): Replace the temporary total with the subtotal plus delivery.
    int totalCents = 0;
    std::cout << std::fixed << std::setprecision(2);
    std::cout << "Subtotal: $" << static_cast<double>(subtotalCents) / 100 << "\n";
    std::cout << "Amount due: $" << static_cast<double>(totalCents) / 100 << "\n";
    return 0;
}
