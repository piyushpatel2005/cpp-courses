#include <iostream>
class Box {
public:
    // TODO (Task 1): Replace the temporary capacity with the shared limit of 8.
    static const int capacity = 0;
    bool fits(int items) const {
        // TODO (Task 2): Replace the temporary return with the inclusive bounds check.
        return false;
    }
};
const int Box::capacity;
int main() {
    Box carton;
    std::cout << "Capacity: " << Box::capacity << '\n';
    std::cout << "Fits: " << carton.fits(8) << ' ' << carton.fits(9)
              << ' ' << carton.fits(-1) << '\n';
}
