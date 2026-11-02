#include <iostream>
constexpr unsigned int borrow = 0b001u;
constexpr unsigned int edit = 0b010u;
int main() {
    unsigned int permissions = 0b101u;
    // TODO (Task 1): Replace the temporary false with a borrow-bit check on permissions.
    bool canBorrow = false;
    // TODO (Task 2): Replace the temporary true with an edit-bit check on permissions.
    bool canEdit = true;
    std::cout << std::boolalpha;
    std::cout << "Borrow: " << canBorrow << '\n';
    std::cout << "Edit: " << canEdit << '\n';
}
