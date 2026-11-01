#include <vector>
#include <iostream>
int main() {
    std::vector<int> stock{7, 2, 0, 5};
    int total = 0;
    for (int units : stock) {
        // TODO (Task 1): Add every units value to total here.
    }
    std::cout << "Stock units: " << total << '\n';
    int low = 0;
    for (int units : stock) {
        // TODO (Task 2): Increment low here only for a bin with fewer than three units.
    }
    std::cout << "Low bins: " << low << '\n';
}
