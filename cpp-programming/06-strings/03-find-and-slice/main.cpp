#include <iostream>
#include <string>
#include <cstddef>

std::string afterSeparator(std::string text, std::size_t position) {
    // TODO (Task 2): Replace the temporary return value with the text after position.
    return "";
}

int main() {
    std::string record = "club:Garden";
    // TODO (Task 1): Replace the temporary not-found value with a search for the colon.
    std::size_t separator = std::string::npos;
    if (separator != std::string::npos) {
        std::cout << "Separator: " << separator << '\n';
    } else {
        std::cout << "Separator: missing\n";
    }
    std::cout << "Name: " << afterSeparator(record, 4) << '\n';
    return 0;
}
