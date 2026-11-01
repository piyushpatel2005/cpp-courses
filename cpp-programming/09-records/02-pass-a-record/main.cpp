#include <string>
#include <iostream>
struct Item {
    std::string name;
    int units;
};
bool hasStock(const Item& item) {
    // TODO (Task 1): Replace the temporary return with the positive-units check.
    return false;
}
void addUnits(Item& item, int delivered) {
    // TODO (Task 2): Add delivered to this item's units.
}
int main() {
    Item pens{"Pens", 6};
    std::cout << "Available: " << hasStock(pens) << '\n';
    Item pads{"Pads", 2};
    addUnits(pads, 5);
    std::cout << "Updated units: " << pads.units << '\n';
}
