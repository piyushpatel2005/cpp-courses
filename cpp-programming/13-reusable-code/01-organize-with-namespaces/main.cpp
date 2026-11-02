#include <iostream>
namespace morning {
    int places() { return 18; }
}
namespace evening {
    int places() { return 24; }
}
int main() {
    // TODO (Task 1): Replace the temporary zero with a call to the morning places function.
    int morningPlaces = 0;
    // TODO (Task 2): Replace the temporary zero with a call to the evening places function.
    int eveningPlaces = 0;
    std::cout << "Morning: " << morningPlaces << '\n';
    std::cout << "Evening: " << eveningPlaces << '\n';
}
