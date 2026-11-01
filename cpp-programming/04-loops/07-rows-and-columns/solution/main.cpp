#include <iostream>

int main() {
    for (int row = 1; row <= 3; row = row + 1) {
        for (int seat = 1; seat <= 2; seat = seat + 1) {
            std::cout << "Seat " << row << '-' << seat << '\n';
        }
    }
    return 0;
}
