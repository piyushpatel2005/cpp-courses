#include <string>
#include <vector>
#include <iostream>
struct Item {
    std::string name;
    int units;
};
int main() {
    std::vector<Item> arrivals{{"Pens", 2}};
    arrivals.push_back(Item{"Folders", 6});
    std::cout << "Arrivals: " << arrivals.size();
    if (arrivals.size() > 1) {
        std::cout << " " << arrivals[1].name << " " << arrivals[1].units;
    }
    std::cout << '\n';
    std::vector<Item> catalog{{"Pads", 5}, {"Clips", 9}};
    int total = 0;
    for (const Item& item : catalog) {
        // Task 2: total the catalog units.
    }
    std::cout << "Catalog units: " << total << '\n';
}
