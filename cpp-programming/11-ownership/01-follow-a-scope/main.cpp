#include <iostream>
int main() {
    int collected = 100;
    {
        int subtotal = 3 * 75;
        // TODO (Task 1): Add subtotal to collected before leaving this block.
    }
    std::cout << "Collected cents: " << collected << '\n';
}
