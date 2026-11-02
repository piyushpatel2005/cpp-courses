#include <iostream>
int main() {
    int smallBin = 3;
    int largeBin = 12;
    // TODO (Task 1): Replace the temporary target address with the address of largeBin.
    int* selected = &smallBin;
    std::cout << "Selected units: " << *selected << '\n';
    int reserve = 4;
    int* reservePointer = &reserve;
    // TODO (Task 2): Add five to the integer reached through reservePointer here.
    std::cout << "Reserve: " << reserve << '\n';
}
