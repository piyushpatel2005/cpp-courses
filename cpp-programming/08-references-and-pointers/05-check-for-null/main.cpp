#include <iostream>
int readOrMissing(const int* units) {
    if (units == nullptr) {
        // TODO (Task 1): Replace the temporary return value with the missing-target marker.
        return -99;
    }
    // TODO (Task 2): Replace the temporary return value by reading through the live units pointer.
    return -99;
}
int main() {
    int stock = 8;
    std::cout << "Missing: " << readOrMissing(nullptr) << '\n';
    std::cout << "Present: " << readOrMissing(&stock) << '\n';
}
