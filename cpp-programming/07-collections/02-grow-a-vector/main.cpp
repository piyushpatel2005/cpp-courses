#include <vector>
#include <iostream>
int main() {
    std::vector<int> morning{3, 6};
    // TODO (Task 1): Append the new delivery to morning before its size is printed.
    std::cout << "Morning count: " << morning.size() << '\n';
    if (morning.size() > 2) {
        std::cout << "Morning added: " << morning[2] << '\n';
    }
    std::vector<int> afternoon{8};
    // TODO (Task 2): Append the new delivery to afternoon before its elements are printed.
    std::cout << "Afternoon total: " << afternoon[0];
    if (afternoon.size() > 1) {
        std::cout << " + " << afternoon[1];
    }
    std::cout << '\n';
}
