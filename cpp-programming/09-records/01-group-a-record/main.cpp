#include <string>
#include <iostream>
struct Item {
    std::string name;
    int units;
};
int main() {
    Item item{
        // TODO (Task 1): Replace the temporary name initializer.
        "Pending",
        // TODO (Task 2): Replace the temporary units initializer.
        0
    };
    std::cout << "Item: " << item.name << '\n';
    std::cout << "Units: " << item.units << '\n';
}
