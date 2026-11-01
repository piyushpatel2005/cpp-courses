#include <iostream>
#include <string>

int main() {
    std::string heading = "garden club";
    heading[0] = 'G';
    std::cout << "Heading: " << heading << '\n';

    std::string status = "Booking";
    status += " confirmed";
    std::cout << "Status: " << status << '\n';
    return 0;
}
