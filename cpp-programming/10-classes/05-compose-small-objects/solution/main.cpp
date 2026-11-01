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
    Delivery(int kg, int rate) : weight(kg), centsPerKg(rate) {}
    int kg() const { return weight.kg(); }
    int cost() const { return weight.kg() * centsPerKg; }
};
int main() {
    Delivery parcel(3, 80);
    std::cout << "Kilograms: " << parcel.kg() << '\n';
    std::cout << "Cost cents: " << parcel.cost() << '\n';
}
