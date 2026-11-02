#include <iostream>

int afterReservation(int seats) {
    int adjusted = seats - 7;
    return adjusted;
}

int main() {
    int seats = 30;
    std::cout << "Remaining: " << afterReservation(seats) << '\n';
    std::cout << "Original: " << seats << '\n';
    return 0;
}
