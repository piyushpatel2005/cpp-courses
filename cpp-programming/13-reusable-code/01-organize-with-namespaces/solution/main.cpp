#include <iostream>
namespace morning {
    int places() { return 18; }
}
namespace evening {
    int places() { return 24; }
}
int main() {
    int morningPlaces = morning::places();
    int eveningPlaces = evening::places();
    std::cout << "Morning: " << morningPlaces << '\n';
    std::cout << "Evening: " << eveningPlaces << '\n';
}
