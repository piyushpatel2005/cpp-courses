#include <cstddef>
#include <vector>
#include <iostream>
int main() {
    std::vector<int> stock{4, 9, 2, 7};
    int total = 0;
    for (int units : stock) {
        total += units;
    }
    std::cout << "Units: " << total << '\n';
    int largeBins = 0;
    for (std::size_t i = 0; i < stock.size(); ++i) {
        // Task 2: count values greater than five.
    }
    std::cout << "Large bins: " << largeBins << '\n';
}
