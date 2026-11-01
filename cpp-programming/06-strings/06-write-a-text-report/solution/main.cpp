#include <iostream>
#include <sstream>
#include <string>

std::string memberLabel(std::string first, std::string last) {
    return first + " " + last;
}

int main() {
    std::istringstream source("The Quiet Orchard\n");
    std::string title = "";
    if (std::getline(source, title)) {
        std::cout << "Book: " << title << '\n';
    } else {
        std::cout << "Book not read\n";
    }
    std::cout << "Member: " << memberLabel("Lena", "Ortiz") << '\n';
    return 0;
}
