#include <iostream>
#include <vector>
int sum(const std::vector<int>& values) {
    int total = 0;
    for (auto position = values.begin(); position != values.end(); ++position) {
        // TODO (Task 1): Add the value at position to total here.
    }
    return total;
}
int main() {
    std::vector<int> counts{3, 6, 4};
    std::vector<int> empty;
    std::cout << "Total: " << sum(counts) << '\n';
    std::cout << "Empty: " << sum(empty) << '\n';
}
