#include <iostream>
#include <map>
#include <string>
int quantity(const std::map<std::string, int>& stock, const std::string& item) {
    auto position = stock.find(item);
    if (position == stock.end()) { return 0; }
    // TODO (Task 1): Replace the temporary return with the found entry's mapped value.
    return -1;
}
int main() {
    const std::map<std::string, int> stock{{"cups", 12}, {"plates", 20}};
    std::cout << "Cups: " << quantity(stock, "cups") << '\n';
    std::cout << "Napkins: " << quantity(stock, "napkins") << '\n';
    std::cout << "Keys: " << stock.size() << '\n';
}
