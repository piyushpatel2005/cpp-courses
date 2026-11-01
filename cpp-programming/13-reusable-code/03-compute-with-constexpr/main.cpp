#include <array>
#include <iostream>
constexpr int capacity(int shelves) {
    // TODO (Task 1): Replace the temporary return with the capacity for the given shelves.
    return 0;
}
int main() {
    constexpr int firstCapacity = capacity(3);
    // TODO (Task 2): Replace the temporary shelf count with the requested fixed count.
    constexpr int secondShelves = 0;
    std::array<int, firstCapacity> first = {};
    std::array<int, secondShelves * 4> second = {};
    std::cout << "First capacity: " << first.size() << '\n';
    std::cout << "Second capacity: " << second.size() << '\n';
}
