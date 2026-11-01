#include <vector>
#include <iostream>
int main() {
    std::vector<std::vector<int>> shelves{{3, 5, 2}, {7, 4, 6}};
    // TODO (Task 1): Replace the temporary value with row 1, column 2 of shelves.
    int selected = 0;
    std::cout << "Selected: " << selected << '\n';
    int total = 0;
    for (std::vector<int> row : shelves) {
        for (int units : row) {
            // TODO (Task 2): Add the current bin units to total inside this inner loop.
        }
    }
    std::cout << "Table total: " << total << '\n';
}
