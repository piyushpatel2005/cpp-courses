#include <iostream>

int orderCents(int itemsCents, int feeCents = 75) {
    return itemsCents + feeCents;
}

int main() {
    std::cout << "Standard: " << orderCents(500) << '\n';
    std::cout << "Custom: " << orderCents(500, 20) << '\n';
    return 0;
}
