#include <iostream>
int main() {
    int first = 4;
    int second = 10;
    const int* view = &first;
    view = &second;
    std::cout << "Viewed: " << *view << '\n';
    int reserve = 7;
    int* const link = &reserve;
    *link += 2;
    std::cout << "Linked: " << reserve << '\n';
}
