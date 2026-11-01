#include <vector>
#include <iostream>
int main() {
    std::vector<int> corrected{2, 7};
    if (!corrected.empty()) {
        corrected[0] = 11;
    }
    std::cout << "Corrected: " << corrected[0] << '\n';
    std::vector<int> canceled{6, 4, 9};
    if (!canceled.empty()) {
        // Task 2: remove the last count.
    }
    std::cout << "Remaining: " << canceled.size() << '\n';
}
