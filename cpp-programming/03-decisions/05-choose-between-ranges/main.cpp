#include <iostream>
#include <string>

int main() {
    // Supplied probe: repeat the same decision for nearby values.
    for (int age = 12; age <= 18; ++age) {
        std::string category = "Pending";
        if (age < 13) {
            // TODO (Task 1): Assign the child label to category in this branch.
        } else if (age < 18) {
            // TODO (Task 2): Assign the teen label to category in this branch.
        } else {
            // TODO (Task 3): Assign the adult label to category in this branch.
        }
        std::cout << "Age " << age << ": " << category << "\n";
    }
    return 0;
}
