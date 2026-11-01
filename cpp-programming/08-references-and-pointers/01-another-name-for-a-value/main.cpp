#include <iostream>
int main() {
    int units = 9;
    // TODO (Task 1): Change the type of restock from a copy to a reference to units.
    int restock = units;
    restock += 4;
    std::cout << "Units after restock: " << units << '\n';
}
