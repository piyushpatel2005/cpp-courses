#include <iostream>

int seatsForRows(int rows);

int main() {
    std::cout << "Two rows: " << seatsForRows(2) << '\n';
    std::cout << "Four rows: " << seatsForRows(4) << '\n';
    return 0;
}

int seatsForRows(int rows) {
    return rows * 6;
}
