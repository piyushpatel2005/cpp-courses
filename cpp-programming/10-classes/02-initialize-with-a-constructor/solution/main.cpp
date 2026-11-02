#include <iostream>
class Ticket {
private:
    int cents;
    int quantity;
public:
    Ticket(int price, int count) : cents(price), quantity(count) {}
    int total() { return cents * quantity; }
};
int main() {
    Ticket adult(350, 2);
    Ticket child(125, 3);
    std::cout << "Adult cents: " << adult.total() << '\n';
    std::cout << "Child cents: " << child.total() << '\n';
}
