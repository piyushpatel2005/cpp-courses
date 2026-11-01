#include <iostream>

int main() {
    int meters = 9;
    int displays = 2;
    double perDisplay = static_cast<double>(meters) / displays;
    std::cout << "Meters per display: " << perDisplay << "\n";
    return 0;
}
