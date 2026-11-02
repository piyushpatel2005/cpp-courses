#include <iostream>

int main() {
    int requested = 0;
    int inspections = 0;
    do {
        inspections = inspections + 1;
    } while (inspections < requested);
    std::cout << "Inspections: " << inspections << '\n';
    return 0;
}
