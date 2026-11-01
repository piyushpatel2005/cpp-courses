#include <vector>
#include <iostream>
int totalUnits(const std::vector<int>& values) {
    // TODO (Task 1): Replace the temporary starting value with the initial value for a sum.
    int total = -1;
    for (int value : values) {
        // TODO (Task 2): Add the current value to total here.
    }
    return total;
}
int main() {
    std::vector<int> empty{};
    std::vector<int> stock{3, 8, 4};
    std::cout << "Empty total: " << totalUnits(empty) << '\n';
    std::cout << "Stock total: " << totalUnits(stock) << '\n';
}
