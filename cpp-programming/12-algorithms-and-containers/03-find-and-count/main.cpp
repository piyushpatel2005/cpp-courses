#include <algorithm>
#include <iostream>
#include <vector>
bool contains(const std::vector<int>& values, int wanted) {
    // TODO (Task 1): Replace the temporary return with a find-and-end comparison.
    return false;
}
int copies(const std::vector<int>& values, int wanted) {
    // TODO (Task 2): Replace the temporary return with std::count converted to int.
    return 0;
}
int main() {
    std::vector<int> codes{4, 7, 4, 9, 4};
    std::cout << "Found: " << contains(codes, 7) << ' ' << contains(codes, 8) << '\n';
    std::cout << "Copies: " << copies(codes, 4) << '\n';
}
