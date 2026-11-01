#include <iostream>
class Wallet {
private:
    int cents;
public:
    Wallet(int start) : cents(start < 0 ? 0 : start) {}
    bool spend(int amount) {
        if (amount < 0 || amount > cents) { return false; }
        cents -= amount;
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
