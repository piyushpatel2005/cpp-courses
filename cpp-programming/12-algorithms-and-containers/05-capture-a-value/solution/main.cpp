#include <algorithm>
#include <iostream>
#include <vector>
int main() {
    int limit = 15;
    auto affordable = [limit](int price) { return price <= limit; };
    limit = 25;
    std::vector<int> prices{10, 15, 20, 30};
    auto count = std::count_if(prices.begin(), prices.end(), affordable);
    std::cout << "Affordable: " << count << '\n';
    std::cout << "Current limit: " << limit << '\n';
}
