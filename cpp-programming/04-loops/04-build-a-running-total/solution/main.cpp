#include <iostream>

int main() {
    int totalPacks = 0;
    for (int day = 1; day <= 5; day = day + 1) {
        totalPacks = totalPacks + day;
    }
    std::cout << "Packs: " << totalPacks << '\n';
    return 0;
}
