#include <algorithm>
#include <iostream>
#include <list>
#include <string>
int main() {
    std::list<std::string> steps{"Prepare", "Serve"};
    auto position = std::find(steps.begin(), steps.end(), "Serve");
    if (position != steps.end()) {
        steps.insert(position, "Cook");
    }
    std::cout << "Steps:";
    for (std::string step : steps) { std::cout << ' ' << step; }
    std::cout << '\n';
}
