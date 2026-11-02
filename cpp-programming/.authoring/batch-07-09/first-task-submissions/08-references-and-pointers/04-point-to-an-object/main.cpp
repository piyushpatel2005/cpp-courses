#include <iostream>
int main() {
    int smallBin = 3;
    int largeBin = 12;
    int* selected = &largeBin; // Task 1
    std::cout << "Selected units: " << *selected << '\n';
    int reserve = 4;
    int* reservePointer = &reserve;
    // Task 2: update reserve through its pointer.
    std::cout << "Reserve: " << reserve << '\n';
}
