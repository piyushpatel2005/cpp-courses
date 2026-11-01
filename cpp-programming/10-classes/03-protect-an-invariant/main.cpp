#include <iostream>
class Wallet {
private:
    int cents;
public:
    Wallet(int start) : cents(start < 0 ? 0 : start) {}
    bool spend(int amount) {
        // TODO (Task 1): Return false here for a negative amount or one above cents.
        // TODO (Task 2): Subtract the accepted amount from cents here.
        return true;
    }
    int balance() { return cents; }
};
int main() {
    Wallet tooSmall(500);
    bool accepted = tooSmall.spend(600);
    std::cout << "Too much: " << accepted << ' ' << tooSmall.balance() << '\n';
    Wallet negative(500);
    accepted = negative.spend(-20);
    std::cout << "Negative: " << accepted << ' ' << negative.balance() << '\n';
    Wallet normal(500);
    accepted = normal.spend(125);
    std::cout << "Paid: " << accepted << ' ' << normal.balance() << '\n';
}
