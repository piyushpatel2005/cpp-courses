#include <iostream>
int main() {
    int units = 9;
    int& restock = units; // Task 1
    restock += 4;
    std::cout << "Units after restock: " << units << '\n';
}
