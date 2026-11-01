#include <vector>
#include <iostream>
int main() {
    std::vector<int> stock{7, 2, 0, 5};
    int total = 0;
    for (int units : stock) {
        total += units;
    }
    std::cout << "Stock units: " << total << '\n';
    int low = 0;
    for (int units : stock) {
        if (units < 3) {
            ++low;
        }
    }
    std::cout << "Low bins: " << low << '\n';
}
