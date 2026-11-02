#include <iostream>
int boxesFor(int links) {
    if (links <= 0) return 0;
    return 1 + boxesFor(links - 1);
}
int main() {
    std::cout << "Boxes: " << boxesFor(4) << '\n';
    std::cout << "Empty chain: " << boxesFor(0) << '\n';
}
