#include <iostream>
#include <string>
class Delivery {
public:
    virtual std::string label() const { return "Delivery"; }
    virtual ~Delivery() = default;
};
class Pickup : public Delivery {
public:
    std::string label() const override {
        // TODO (Task 1): Replace the temporary pickup label with the requested collection message.
        return "unfinished pickup";
    }
};
class Courier : public Delivery {
public:
    std::string label() const override {
        // TODO (Task 2): Replace the temporary courier label with the requested delivery message.
        return "unfinished courier";
    }
};
int main() {
    Pickup pickup;
    Courier courier;
    const Delivery& first = pickup;
    const Delivery& second = courier;
    std::cout << "First: " << first.label() << '\n';
    std::cout << "Second: " << second.label() << '\n';
}
