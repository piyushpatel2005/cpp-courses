#include <iostream>
int main() {
    int first = 4;
    int second = 10;
    const int* view = &first;
    // TODO (Task 1): Assign the address of second to view here.
    std::cout << "Viewed: " << *view << '\n';
    int reserve = 7;
    int* const link = &reserve;
    // TODO (Task 2): Add two to the integer reached through link here.
    std::cout << "Linked: " << reserve << '\n';
}
