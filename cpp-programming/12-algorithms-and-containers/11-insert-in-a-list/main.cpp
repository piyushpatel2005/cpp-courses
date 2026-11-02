#include <algorithm>
#include <iostream>
#include <list>
#include <string>
int main() {
    std::list<std::string> steps{"Prepare", "Serve"};
    auto position = std::find(steps.begin(), steps.end(), "Serve");
    if (position != steps.end()) {
        // TODO (Task 1): Insert Cook into steps immediately before position.
    }
    std::cout << "Steps:";
    for (std::string step : steps) { std::cout << ' ' << step; }
    std::cout << '\n';
}
