#include <iostream>
class Weight {
private:
    int kilograms;
public:
    Weight(int kg) : kilograms(kg) {}
    int kg() const { return kilograms; }
};
class Delivery {
private:
    Weight weight;
    int centsPerKg;
public:
    Delivery(int kg, int rate)
        // TODO (Task 1): Replace the temporary weight initializer with kg.
        : weight(0), centsPerKg(rate) {}
    int kg() const { return weight.kg(); }
    int cost() const {
        // TODO (Task 2): Replace the temporary return with the weight-based charge.
        return 0;
    }
};
int main() {
    Delivery parcel(3, 80);
    std::cout << "Kilograms: " << parcel.kg() << '\n';
    std::cout << "Cost cents: " << parcel.cost() << '\n';
}
