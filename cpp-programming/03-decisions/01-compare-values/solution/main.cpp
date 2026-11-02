#include <iostream>

int main() {
    int bookings = 18;
    int capacity = 20;
    bool hasSpace = bookings < capacity;
    bool full = bookings == capacity;
    std::cout << std::boolalpha;
    std::cout << "Has space: " << hasSpace << "\n";
    std::cout << "Full: " << full << "\n";
    return 0;
}
