#include <iostream>
#include <memory>
#include <utility>
int main() {
    std::unique_ptr<int> prepared = std::make_unique<int>(45);
    std::unique_ptr<int> active;
    // TODO (Task 1): Move prepared into the existing active owner here.
    std::cout << "Source empty: " << (prepared == nullptr) << '\n';
    std::cout << "Active: " << (active ? *active : -1) << '\n';
}
