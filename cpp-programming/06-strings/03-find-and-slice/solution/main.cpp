#include <iostream>
#include <string>
#include <cstddef>

std::string afterSeparator(std::string text, std::size_t position) {
    return text.substr(position + 1);
}

int main() {
    std::string record = "club:Garden";
    std::size_t separator = record.find(':');
    if (separator != std::string::npos) {
        std::cout << "Separator: " << separator << '\n';
    } else {
        std::cout << "Separator: missing\n";
    }
    std::cout << "Name: " << afterSeparator(record, 4) << '\n';
    return 0;
}
