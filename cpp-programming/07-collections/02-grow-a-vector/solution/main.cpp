#include <vector>
#include <iostream>
int main() {
    std::vector<int> morning{3, 6};
    morning.push_back(9);
    std::cout << "Morning count: " << morning.size() << '\n';
    if (morning.size() > 2) {
        std::cout << "Morning added: " << morning[2] << '\n';
    }
    std::vector<int> afternoon{8};
    afternoon.push_back(4);
    std::cout << "Afternoon total: " << afternoon[0];
    if (afternoon.size() > 1) {
        std::cout << " + " << afternoon[1];
    }
    std::cout << '\n';
}
