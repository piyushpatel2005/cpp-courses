#include <vector>
#include <iostream>
int totalUnits(const std::vector<int>& values) {
    int total = 0; // Task 1
    for (int value : values) {
        // Task 2: add the current value.
    }
    return total;
}
int main() {
    std::vector<int> empty{};
    std::vector<int> stock{3, 8, 4};
    std::cout << "Empty total: " << totalUnits(empty) << '\n';
    std::cout << "Stock total: " << totalUnits(stock) << '\n';
}
