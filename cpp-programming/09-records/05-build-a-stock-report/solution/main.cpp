#include <string>
#include <vector>
#include <iostream>
enum class StockState { ready, ordered };
struct Item {
    std::string name;
    int units;
    StockState state;
};
int readyUnits(const std::vector<Item>& catalog) {
    int total = 0;
    for (const Item& item : catalog) {
        if (item.state == StockState::ready) {
            total += item.units;
        }
    }
    return total;
}
int orderedItems(const std::vector<Item>& catalog) {
    int count = 0;
    for (const Item& item : catalog) {
        if (item.state == StockState::ordered) {
            ++count;
        }
    }
    return count;
}
int main() {
    std::vector<Item> catalog{
        {"Pens", 8, StockState::ready},
        {"Pads", 3, StockState::ordered},
        {"Clips", 5, StockState::ready}
    };
    std::cout << "Ready units: " << readyUnits(catalog) << '\n';
    std::cout << "Ordered items: " << orderedItems(catalog) << '\n';
}
