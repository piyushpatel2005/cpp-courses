#include <iostream>
#include <string>
#include <vector>
#include <cstddef>
class Plan {
private:
    std::string name;
    std::vector<std::string> stops;
public:
    Plan(std::string label) : name(label), stops{"Library"} {}
    void addStop(std::string stop) {
        // TODO (Task 1): Append stop to this plan's stops vector.
    }
    std::size_t count() const { return stops.size(); }
    std::string label() const { return name; }
};
int main() {
    Plan original("Saturday");
    Plan revised = original;
    revised.addStop("Market");
    std::cout << "Original stops: " << original.count() << '\n';
    std::cout << "Revised stops: " << revised.count() << '\n';
    std::cout << "Label: " << revised.label() << '\n';
}
