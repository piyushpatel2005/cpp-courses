#include <iostream>
class Price {
private:
    int value;
public:
    Price(int cents) : value(cents) {}
    int cents() const {
        // TODO (Task 1): Replace the temporary return with the stored value.
        return 0;
    }
};
void show(const Price& price) {
    std::cout << "Price cents: " << price.cents() << '\n';
}
int main() {
    const Price label(275);
    show(label);
}
