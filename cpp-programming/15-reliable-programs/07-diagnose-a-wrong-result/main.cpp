#include <iostream>
#include <vector>
int positiveTotal(const std::vector<int>& values) {
    int total = 0;
    for (int value : values) {
        // TODO (Task 1): Repair this condition to select only positive values; keep the addition.
        if (value < 0) total += value;
    }
    return total;
}
int main() {
    std::cout << "Mixed: " << positiveTotal({8, -3, 0, 5}) << '\n';
    std::cout << "No positives: " << positiveTotal({-4, 0}) << '\n';
    std::cout << "Empty: " << positiveTotal({}) << '\n';
}
