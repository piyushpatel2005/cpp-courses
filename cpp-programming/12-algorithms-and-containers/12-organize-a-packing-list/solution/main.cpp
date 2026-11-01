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
    std::sort(weights.begin(), weights.end(), smallerFirst);
    return weights;
}
int heavyCount(const std::vector<int>& weights) {
    return static_cast<int>(std::count_if(weights.begin(), weights.end(),
        [](int kg) { return kg >= 5; }));
}
std::set<std::string> destinations(const std::vector<std::string>& names) {
    std::set<std::string> result;
    for (std::string name : names) {
        result.insert(name);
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
