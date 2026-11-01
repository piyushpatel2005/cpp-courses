#include <algorithm>
#include <iostream>
#include <vector>
bool contains(const std::vector<int>& values, int wanted) {
    return std::find(values.begin(), values.end(), wanted) != values.end();
}
int copies(const std::vector<int>& values, int wanted) {
    return static_cast<int>(std::count(values.begin(), values.end(), wanted));
}
int main() {
    std::vector<int> codes{4, 7, 4, 9, 4};
    std::cout << "Found: " << contains(codes, 7) << ' ' << contains(codes, 8) << '\n';
    std::cout << "Copies: " << copies(codes, 4) << '\n';
}
