#include <iostream>

int main() {
    int packs = 3;
    int cupsPerPack = 6;
    int spareCups = 4;
    int tables = 2;
    int mainChairs = 5;
    int extraChairs = 2;
    int cups = packs * cupsPerPack + spareCups;
    int chairs = tables * (mainChairs + extraChairs);
    std::cout << "Cups: " << cups << "\n";
    std::cout << "Chairs: " << chairs << "\n";
    return 0;
}
