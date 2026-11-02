#include <iostream>
#include <limits>
bool canAdd(int a, int b) {
    if (a < 0 || b < 0) return false;
    return a <= std::numeric_limits<int>::max() - b;
}
bool addChecked(int a, int b, int& result) {
    if (!canAdd(a, b)) return false;
    result = a + b;
    return true;
}
int main() {
    std::cout << std::boolalpha;
    std::cout << "Small fits: " << canAdd(12, 8) << '\n';
    std::cout << "Too large fits: " << canAdd(std::numeric_limits<int>::max(), 1) << '\n';
    int result = -1;
    bool added = addChecked(12, 8, result);
    std::cout << "Added: " << added << ' ' << result << '\n';
}
