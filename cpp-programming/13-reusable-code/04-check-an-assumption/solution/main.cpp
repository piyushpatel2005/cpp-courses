#include <cassert>
#include <iostream>
constexpr int shelfCount = 4;
static_assert(shelfCount > 0, "Shelf count must be positive");
int freePlaces(int capacity, int used) {
    assert(used >= 0 && used <= capacity);
    return capacity - used;
}
int main() {
    std::cout << "Configured shelves: " << shelfCount << '\n';
    std::cout << "Free places: " << freePlaces(20, 7) << '\n';
}
