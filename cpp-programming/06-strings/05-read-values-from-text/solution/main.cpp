#include <iostream>
#include <sstream>
#include <string>

int main() {
    std::istringstream record("Notebooks 8");
    std::string item = "";
    int quantity = 0;
    if (record >> item >> quantity) {
        std::cout << "Order: " << item << ' ' << quantity << '\n';
    } else {
        std::cout << "Order not read\n";
    }
    return 0;
}
