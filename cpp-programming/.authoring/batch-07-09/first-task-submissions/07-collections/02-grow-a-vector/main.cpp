#include <vector>
#include <iostream>
int main() {
    std::vector<int> morning{3, 6};
    morning.push_back(9);
    std::cout << "Morning count: " << morning.size() << '\n';
    std::vector<int> afternoon{8};
    // Task 2: append to afternoon.
    std::cout << "Afternoon total: " << afternoon[0];
    if (afternoon.size() > 1) {
        std::cout << " + " << afternoon[1];
    }
    std::cout << '\n';
}
