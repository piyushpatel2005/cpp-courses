#include <cstddef>
#include <vector>
#include <iostream>
int main() {
    std::vector<int> stock{4, 9, 2, 7};
    int total = 0;
    for (int units : stock) {
        // TODO (Task 1): Add the current units value to total here.
    }
    std::cout << "Units: " << total << '\n';
    int largeBins = 0;
    for (std::size_t i = 0; i < stock.size(); ++i) {
        // TODO (Task 2): Increment largeBins here only when stock[i] is greater than five.
    }
    std::cout << "Large bins: " << largeBins << '\n';
}
