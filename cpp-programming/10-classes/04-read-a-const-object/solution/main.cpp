#include <iostream>
class Price {
private:
    int value;
public:
    Price(int cents) : value(cents) {}
    int cents() const { return value; }
};
void show(const Price& price) {
    std::cout << "Price cents: " << price.cents() << '\n';
}
int main() {
    const Price label(275);
    show(label);
}
