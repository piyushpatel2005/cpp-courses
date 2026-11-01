#include <string>
#include <iostream>
enum class StockState { ready, ordered };
std::string label(StockState state) {
    switch (state) {
        case StockState::ready:
            // TODO (Task 1): Replace this temporary return with the ready-state label.
            return "Pending";
        case StockState::ordered:
            // TODO (Task 2): Replace this temporary return with the ordered-state label.
            return "Pending";
    }
    return "Unknown";
}
int main() {
    std::cout << "Ready label: " << label(StockState::ready) << '\n';
    std::cout << "Order label: " << label(StockState::ordered) << '\n';
}
