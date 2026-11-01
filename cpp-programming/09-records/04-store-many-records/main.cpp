#include <string>
#include <vector>
#include <iostream>
struct Item {
    std::string name;
    int units;
};
int main() {
    std::vector<Item> arrivals{{"Pens", 2}};
    // TODO (Task 1): Append the Folders record to arrivals here.
    std::cout << "Arrivals: " << arrivals.size();
    if (arrivals.size() > 1) {
        std::cout << " " << arrivals[1].name << " " << arrivals[1].units;
    }
    std::cout << '\n';
    std::vector<Item> catalog{{"Pads", 5}, {"Clips", 9}};
    int total = 0;
    for (const Item& item : catalog) {
        // TODO (Task 2): Add the current item's units to total.
    }
    std::cout << "Catalog units: " << total << '\n';
}
