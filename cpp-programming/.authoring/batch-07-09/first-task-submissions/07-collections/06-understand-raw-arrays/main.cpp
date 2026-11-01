#include <iostream>
int main() {
    int counts[3]{6, 1, 8};
    int first = counts[0]; // Task 1
    std::cout << "First: " << first << '\n';
    int total = 0;
    for (int count : counts) {
        // Task 2: add this value.
    }
    std::cout << "Raw total: " << total << '\n';
}
