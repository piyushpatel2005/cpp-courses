#include <cmath>
#include <iostream>
int main() {
    double area = 81.0;
    double change = -4.5;
    double estimate = 6.6;
    double side = std::sqrt(area);
    double magnitude = std::abs(change);
    double rounded = std::round(estimate);
    std::cout << "Side: " << side << '\n';
    std::cout << "Magnitude: " << magnitude << '\n';
    std::cout << "Rounded: " << rounded << '\n';
}
