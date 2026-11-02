#include <iostream>
int readOrMissing(const int* units) {
    if (units == nullptr) {
        return -1; // Task 1
    }
    return *units; // Task 2
}
int main() {
    int stock = 8;
    std::cout << "Missing: " << readOrMissing(nullptr) << '\n';
    std::cout << "Present: " << readOrMissing(&stock) << '\n';
}
