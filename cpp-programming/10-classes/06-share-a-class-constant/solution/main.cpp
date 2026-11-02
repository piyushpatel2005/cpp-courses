#include <iostream>
class Box {
public:
    static const int capacity = 8;
    bool fits(int items) const { return items >= 0 && items <= capacity; }
};
const int Box::capacity;
int main() {
    Box carton;
    std::cout << "Capacity: " << Box::capacity << '\n';
    std::cout << "Fits: " << carton.fits(8) << ' ' << carton.fits(9)
              << ' ' << carton.fits(-1) << '\n';
}
