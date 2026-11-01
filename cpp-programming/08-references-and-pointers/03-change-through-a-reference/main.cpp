#include <iostream>
void restock(int& units, int delivered) {
    // TODO (Task 1): Add delivered to the referenced units here.
}
int main() {
    int pens = 5;
    restock(pens, 4);
    std::cout << "Pens: " << pens << '\n';
    int pads = 2;
    restock(pads, 6);
    std::cout << "Pads: " << pads << '\n';
}
