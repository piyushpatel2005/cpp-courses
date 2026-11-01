#include <iostream>
constexpr unsigned int edit = 0b010u;
int main() {
    unsigned int granted = 0b001u;
    granted |= edit;
    unsigned int restricted = 0b111u;
    restricted &= ~edit;
    std::cout << "Granted: " << granted << '\n';
    std::cout << "Restricted: " << restricted << '\n';
}
