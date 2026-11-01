#include <array>
#include <iostream>
int main() {
    std::array<int, 3> stock{8, 5, 12};
    int middle = stock[1]; // Task 1
    std::cout << "Middle: " << middle << '\n';
    std::size_t compartments = stock.size(); // Task 2
    std::cout << "Compartments: " << compartments << '\n';
}
