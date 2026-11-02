#include <iostream>

int main() {
    int capacity = 0;
    for (int row = 1; row <= 4; row = row + 1) {
        capacity = capacity + row + 2;
    }
    std::cout << "Capacity: " << capacity << '\n';

    int reservedRows = 0;
    for (int row = 1; row <= 4; row = row + 1) {
        if (row <= 2) {
            reservedRows = reservedRows + 1;
        }
    }
    std::cout << "Reserved rows: " << reservedRows << '\n';
    return 0;
}
