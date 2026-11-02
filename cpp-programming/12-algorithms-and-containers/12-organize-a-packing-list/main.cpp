#include <algorithm>
#include <iostream>
#include <set>
#include <string>
#include <vector>

// Return true when the first value should come earlier.
bool smallerFirst(int left, int right) {
    return left < right;
}

std::vector<int> ordered(std::vector<int> weights) {
    // TODO (Task 1): Sort the weights copy using smallerFirst as the third argument.
    return weights;
}
int heavyCount(const std::vector<int>& weights) {
    // TODO (Task 2): Replace the temporary return with count_if for weights of at least 5 kg.
    return 0;
}
std::set<std::string> destinations(const std::vector<std::string>& names) {
    std::set<std::string> result;
    for (std::string name : names) {
        // TODO (Task 3): Insert the current name into result here.
    }
    return result;
}
int main() {
    std::vector<int> weights{7, 2, 5, 2};
    std::cout << "Weights:";
    for (int kg : ordered(weights)) { std::cout << ' ' << kg; }
    std::cout << '\n';
    std::cout << "Heavy parcels: " << heavyCount(weights) << '\n';
    std::cout << "Destinations:";
    for (std::string name : destinations({"West", "East", "West"})) {
        std::cout << ' ' << name;
    }
    std::cout << '\n';
}
