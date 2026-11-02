#include <string>
#include <iostream>
struct Item {
    std::string name;
    int units;
};
int main() {
    Item item{"Notebooks", 14};
    std::cout << "Item: " << item.name << '\n';
    std::cout << "Units: " << item.units << '\n';
}
