#include <iostream>
#include <vector>
#include <cstddef>
class Basket {
private:
    std::vector<int> prices;
public:
    void add(int cents) {
        if (cents < 0) { return; }
        // TODO (Task 1): Append the accepted cents value to prices here.
    }
    std::size_t count() const { return prices.size(); }
    int total() const {
        // TODO (Task 2): Replace the temporary return with a loop that sums prices.
        return 0;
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
