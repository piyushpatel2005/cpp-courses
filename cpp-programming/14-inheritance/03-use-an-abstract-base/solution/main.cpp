#include <iostream>
class FeePolicy {
public:
    virtual int cents(int days) const = 0;
    virtual ~FeePolicy() = default;
};
class DailyFee : public FeePolicy {
public:
    int cents(int days) const override { return days * 25; }
};
class FreeLoan : public FeePolicy {
public:
    int cents(int days) const override { return 0; }
};
int main() {
    DailyFee daily;
    FreeLoan free;
    const FeePolicy& paidView = daily;
    const FeePolicy& freeView = free;
    std::cout << "Daily cents: " << paidView.cents(3) << '\n';
    std::cout << "Free cents: " << freeView.cents(3) << '\n';
}
