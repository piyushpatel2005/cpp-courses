#include <iostream>
#include <memory>
int main() {
    std::unique_ptr<int> reserved = std::make_unique<int>(32);
    std::cout << "Reserved: " << (reserved ? *reserved : -1) << '\n';
}
