#include <iostream>

// TODO (Task 1): Replace the temporary default for feeCents in this parameter list.
int orderCents(int itemsCents, int feeCents = 0) {
    return itemsCents + feeCents;
}

int main() {
    std::cout << "Standard: " << orderCents(500) << '\n';
    std::cout << "Custom: " << orderCents(500, 20) << '\n';
    return 0;
}
