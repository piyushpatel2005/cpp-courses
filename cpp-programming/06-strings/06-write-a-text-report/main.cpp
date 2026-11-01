#include <iostream>
#include <sstream>
#include <string>

std::string memberLabel(std::string first, std::string last) {
    // TODO (Task 2): Replace the temporary return value with first and last joined by one space.
    return "";
}

int main() {
    std::istringstream source("The Quiet Orchard\n");
    std::string title = "";
    // TODO (Task 1): Replace the temporary false condition with a checked full-line read into title.
    if (false) {
        std::cout << "Book: " << title << '\n';
    } else {
        std::cout << "Book not read\n";
    }
    std::cout << "Member: " << memberLabel("Lena", "Ortiz") << '\n';
    return 0;
}
