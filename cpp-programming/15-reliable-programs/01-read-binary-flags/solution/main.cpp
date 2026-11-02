#include <iostream>
constexpr unsigned int borrow = 0b001u;
constexpr unsigned int edit = 0b010u;
int main() {
    unsigned int permissions = 0b101u;
    bool canBorrow = (permissions & borrow) != 0;
    bool canEdit = (permissions & edit) != 0;
    std::cout << std::boolalpha;
    std::cout << "Borrow: " << canBorrow << '\n';
    std::cout << "Edit: " << canEdit << '\n';
}
