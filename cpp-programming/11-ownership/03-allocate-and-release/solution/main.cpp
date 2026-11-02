#include <iostream>
int main() {
    int* seats = new int(24);
    std::cout << "Seats: " << *seats << '\n';
    delete seats;
    seats = nullptr;
    std::cout << "Cleared: " << (seats == nullptr) << '\n';
}
