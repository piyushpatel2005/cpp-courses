#include <iostream>
#include <string>

int main() {
    int capacity = 12;
    // Supplied probe: repeat the same decision for nearby values.
    for (int booked = 11; booked <= 13; ++booked) {
        std::string status = "Pending";
        if (booked < capacity) {
            // TODO (Task 1): Assign the available-places message to status in this branch.
        } else {
            // TODO (Task 2): Assign the fully-booked message to status in this branch.
        }
        std::cout << "Booked " << booked << ": " << status << "\n";
    }
    return 0;
}
