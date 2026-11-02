#include <iostream>
#include <iomanip>

int main() {
    int quantity = 3;
    int unitCents = 275;
    int deliveryCents = 125;
    int subtotalCents = quantity * unitCents;
    int totalCents = subtotalCents + deliveryCents;
    std::cout << std::fixed << std::setprecision(2);
    std::cout << "Subtotal: $" << static_cast<double>(subtotalCents) / 100 << "\n";
    std::cout << "Amount due: $" << static_cast<double>(totalCents) / 100 << "\n";
    return 0;
}
