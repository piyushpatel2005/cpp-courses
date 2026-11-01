#include <string>
#include <iostream>
enum class StockState { ready, ordered };
std::string label(StockState state) {
    switch (state) {
        case StockState::ready:
            return "In stock"; // Task 1
        case StockState::ordered:
            return "On order"; // Task 2
    }
    return "Unknown";
}
int main() {
    std::cout << "Ready label: " << label(StockState::ready) << '\n';
    std::cout << "Order label: " << label(StockState::ordered) << '\n';
}
