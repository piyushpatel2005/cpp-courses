#include <iostream>
#include <set>
#include <string>
#include <vector>
int main() {
    std::vector<std::string> requests{"Park", "Hall", "Park", "Library"};
    std::set<std::string> destinations;
    for (std::string place : requests) {
        // TODO (Task 1): Insert the current place into destinations here.
    }
    std::cout << "Distinct: " << destinations.size() << '\n';
    std::cout << "Destinations:";
    for (std::string place : destinations) { std::cout << ' ' << place; }
    std::cout << '\n';
}
