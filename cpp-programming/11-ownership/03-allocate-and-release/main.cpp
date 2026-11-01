#include <iostream>
int main() {
    // TODO (Task 1): Replace the temporary value in new int with 24.
    int* seats = new int(0);
    std::cout << "Seats: " << *seats << '\n';
    delete seats;
    seats = nullptr;
    std::cout << "Cleared: " << (seats == nullptr) << '\n';
}
