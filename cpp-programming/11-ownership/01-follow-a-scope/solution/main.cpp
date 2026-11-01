#include <iostream>
int main() {
    int collected = 100;
    {
        int subtotal = 3 * 75;
        collected += subtotal;
    }
    std::cout << "Collected cents: " << collected << '\n';
}
