#include <iostream>
#include <string>

int main() {
    int capacity = 12;
    // Supplied probe: repeat the same decision for nearby values.
    for (int booked = 11; booked <= 13; ++booked) {
        std::string status = "Pending";
        if (booked < capacity) {
            status = "Places available";
        } else {
            status = "Fully booked";
        }
        std::cout << "Booked " << booked << ": " << status << "\n";
    }
    return 0;
}
