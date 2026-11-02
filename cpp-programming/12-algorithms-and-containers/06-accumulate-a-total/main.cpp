#include <iostream>
#include <numeric>
#include <vector>
int payable(const std::vector<int>& prices, int fee) {
    // TODO (Task 1): Replace the temporary return with accumulation starting at fee.
    return 0;
}
int main() {
    std::vector<int> items{125, 250, 75};
    std::vector<int> empty;
    std::cout << "Payable cents: " << payable(items, 50) << '\n';
    std::cout << "Empty cents: " << payable(empty, 50) << '\n';
}
