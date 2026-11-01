#include <vector>
#include <iostream>
int main() {
    std::vector<std::vector<int>> shelves{{3, 5, 2}, {7, 4, 6}};
    int selected = shelves[1][2]; // Task 1
    std::cout << "Selected: " << selected << '\n';
    int total = 0;
    for (std::vector<int> row : shelves) {
        for (int units : row) {
            // Task 2: add the current bin.
        }
    }
    std::cout << "Table total: " << total << '\n';
}
