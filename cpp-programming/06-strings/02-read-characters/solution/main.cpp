#include <iostream>
#include <string>
#include <cstddef>

int main() {
    std::string code = "BOOK";
    char first = code[0];
    std::cout << "First: " << first << '\n';
    std::cout << "Walk: ";
    for (std::size_t index = 0; index < code.size(); index = index + 1) {
        std::cout << code[index];
    }
    std::cout << '\n';
    return 0;
}
