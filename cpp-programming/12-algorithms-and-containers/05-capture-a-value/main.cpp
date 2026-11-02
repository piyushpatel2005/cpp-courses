#include <algorithm>
#include <iostream>
#include <vector>
int main() {
    int limit = 15;
    // TODO (Task 1): Capture limit by value and replace the temporary return with the price check.
    auto affordable = [](int price) { return false; };
    limit = 25;
    std::vector<int> prices{10, 15, 20, 30};
    auto count = std::count_if(prices.begin(), prices.end(), affordable);
    std::cout << "Affordable: " << count << '\n';
    std::cout << "Current limit: " << limit << '\n';
}
