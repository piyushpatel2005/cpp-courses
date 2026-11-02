#include <iostream>
#include <sstream>
#include <string>

int main() {
    std::istringstream record("Notebooks 8");
    std::string item = "";
    int quantity = 0;
    // TODO (Task 1): Replace the temporary false condition by extracting item and quantity from record.
    if (false) {
        std::cout << "Order: " << item << ' ' << quantity << '\n';
    } else {
        std::cout << "Order not read\n";
    }
    return 0;
}
