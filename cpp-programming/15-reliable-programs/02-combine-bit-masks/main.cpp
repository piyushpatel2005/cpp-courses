#include <iostream>
constexpr unsigned int edit = 0b010u;
int main() {
    unsigned int granted = 0b001u;
    // TODO (Task 1): Set the edit bit in granted here using bitwise OR assignment.
    unsigned int restricted = 0b111u;
    // TODO (Task 2): Clear the edit bit in restricted here using an inverted mask.
    std::cout << "Granted: " << granted << '\n';
    std::cout << "Restricted: " << restricted << '\n';
}
