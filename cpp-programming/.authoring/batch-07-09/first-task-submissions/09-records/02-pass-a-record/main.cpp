#include <string>
#include <iostream>
struct Item {
    std::string name;
    int units;
};
bool hasStock(const Item& item) {
    return item.units > 0; // Task 1
}
void addUnits(Item& item, int delivered) {
    // Task 2: update the record.
}
int main() {
    Item pens{"Pens", 6};
    std::cout << "Available: " << hasStock(pens) << '\n';
    Item pads{"Pads", 2};
    addUnits(pads, 5);
    std::cout << "Updated units: " << pads.units << '\n';
}
