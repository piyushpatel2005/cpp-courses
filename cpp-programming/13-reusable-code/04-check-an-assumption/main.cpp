#include <cassert>
#include <iostream>
// TODO (Task 1): Replace the temporary shelf count; keep the positive-count assertion.
constexpr int shelfCount = 1;
static_assert(shelfCount > 0, "Shelf count must be positive");
int freePlaces(int capacity, int used) {
    assert(used >= 0 && used <= capacity);
    // TODO (Task 2): Replace the temporary return with unused places after the assertion.
    return 0;
}
int main() {
    std::cout << "Configured shelves: " << shelfCount << '\n';
    std::cout << "Free places: " << freePlaces(20, 7) << '\n';
}
