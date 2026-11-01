#include <iostream>
#include <limits>
bool canAdd(int a, int b) {
    if (a < 0 || b < 0) return false;
    // TODO (Task 1): Replace the temporary return with a safe nonnegative-addition range check.
    return false;
}
bool addChecked(int a, int b, int& result) {
    if (!canAdd(a, b)) return false;
    // TODO (Task 2): Replace this temporary return: store the safe sum in result, then report success.
    return false;
}
int main() {
    std::cout << std::boolalpha;
    std::cout << "Small fits: " << canAdd(12, 8) << '\n';
    std::cout << "Too large fits: " << canAdd(std::numeric_limits<int>::max(), 1) << '\n';
    int result = -1;
    bool added = addChecked(12, 8, result);
    std::cout << "Added: " << added << ' ' << result << '\n';
}
