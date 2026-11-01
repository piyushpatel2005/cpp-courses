#include <iostream>

int itemsCents(int quantity, int unitCents) {
    // TODO (Task 1): Replace the temporary return value with the items subtotal.
    return 0;
}

int deliveryCents(int subtotalCents) {
    // TODO (Task 2): Replace this temporary return with the free-delivery or fee decision.
    return -1;
}

int main() {
    std::cout << "Items: " << itemsCents(4, 325) << '\n';
    std::cout << "Delivery small: " << deliveryCents(1300) << '\n';
    std::cout << "Delivery boundary: " << deliveryCents(2000) << '\n';
    return 0;
}
