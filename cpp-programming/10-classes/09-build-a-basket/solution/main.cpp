#include <iostream>
#include <vector>
#include <cstddef>
class Basket {
private:
    std::vector<int> prices;
public:
    void add(int cents) {
        if (cents < 0) { return; }
        prices.push_back(cents);
    }
    std::size_t count() const { return prices.size(); }
    int total() const {
        int sum = 0;
        for (int cents : prices) { sum += cents; }
        return sum;
    }
};
int main() {
    Basket basket;
    basket.add(150);
    basket.add(-40);
    basket.add(225);
    std::cout << "Items: " << basket.count() << '\n';
    std::cout << "Total cents: " << basket.total() << '\n';
}
