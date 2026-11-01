#include <iostream>
#include <string>

int main() {
    bool hasBooking = false;
    std::string desk = hasBooking ? "Check-in desk" : "Registration desk";
    std::cout << "Go to: " << desk << "\n";
    return 0;
}
