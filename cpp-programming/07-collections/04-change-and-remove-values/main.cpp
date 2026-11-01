#include <vector>
#include <iostream>
int main() {
    std::vector<int> corrected{2, 7};
    if (!corrected.empty()) {
        // TODO (Task 1): Assign the corrected count to the first element of corrected here.
    }
    std::cout << "Corrected: " << corrected[0] << '\n';
    std::vector<int> canceled{6, 4, 9};
    if (!canceled.empty()) {
        // TODO (Task 2): Remove the last element of canceled inside this nonempty guard.
    }
    std::cout << "Remaining: " << canceled.size() << '\n';
}
