#include <iostream>

int main() {
    int accepted = 0;
    for (int entry = 1; entry <= 7; entry = entry + 1) {
        if (entry == 4) {
            break;
        }
        accepted = accepted + 1;
    }
    std::cout << "Accepted: " << accepted << '\n';

    int available = 0;
    for (int seat = 1; seat <= 5; seat = seat + 1) {
        if (seat == 3) {
            continue;
        }
        available = available + 1;
    }
    std::cout << "Available: " << available << '\n';
    return 0;
}
