#include <iostream>
#include <string>
class Delivery {
public:
    virtual std::string label() const { return "Delivery"; }
    virtual ~Delivery() = default;
};
class Pickup : public Delivery {
public:
    std::string label() const override { return "Collect at desk"; }
};
class Courier : public Delivery {
public:
    std::string label() const override { return "Deliver to door"; }
};
int main() {
    Pickup pickup;
    Courier courier;
    const Delivery& first = pickup;
    const Delivery& second = courier;
    std::cout << "First: " << first.label() << '\n';
    std::cout << "Second: " << second.label() << '\n';
}
