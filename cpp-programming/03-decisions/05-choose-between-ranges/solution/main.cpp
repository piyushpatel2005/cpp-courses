#include <iostream>
#include <string>

int main() {
    // Supplied probe: repeat the same decision for nearby values.
    for (int age = 12; age <= 18; ++age) {
        std::string category = "Pending";
        if (age < 13) {
            category = "Child";
        } else if (age < 18) {
            category = "Teen";
        } else {
            category = "Adult";
        }
        std::cout << "Age " << age << ": " << category << "\n";
    }
    return 0;
}
