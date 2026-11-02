#include <iostream>

int main() {
    int accepted = 0;
    for (int entry = 1; entry <= 7; entry = entry + 1) {
        // TODO (Task 1): Add an if here that breaks at entry 4, before accepted increases.
        accepted = accepted + 1;
    }
    std::cout << "Accepted: " << accepted << '\n';

    int available = 0;
    for (int seat = 1; seat <= 5; seat = seat + 1) {
        // TODO (Task 2): Add an if here that continues at seat 3, before available increases.
        available = available + 1;
    }
    std::cout << "Available: " << available << '\n';
    return 0;
}
