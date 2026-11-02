#include <iostream>

int itemsCents(int quantity, int unitCents) {
    return quantity * unitCents;
}

int deliveryCents(int subtotalCents) {
    if (subtotalCents >= 2000) {
        return 0;
    }
    return 150;
}

int main() {
    std::cout << "Items: " << itemsCents(4, 325) << '\n';
    std::cout << "Delivery small: " << deliveryCents(1300) << '\n';
    std::cout << "Delivery boundary: " << deliveryCents(2000) << '\n';
    return 0;
}
