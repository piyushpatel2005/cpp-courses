#include <iostream>
#include <memory>
int main() {
    // TODO (Task 1): Add a make_unique initializer for an owned integer of 32.
    std::unique_ptr<int> reserved;
    std::cout << "Reserved: " << (reserved ? *reserved : -1) << '\n';
}
