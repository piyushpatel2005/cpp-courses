#include <iostream>
class FeePolicy {
public:
    virtual int cents(int days) const = 0;
    virtual ~FeePolicy() = default;
};
class DailyFee : public FeePolicy {
public:
    int cents(int days) const override {
        // TODO (Task 1): Replace the temporary return with the fee for the given day count.
        return 0;
    }
};
class FreeLoan : public FeePolicy {
public:
    int cents(int days) const override {
        // TODO (Task 2): Replace the temporary return with the free-loan charge.
        return 1;
    }
};
int main() {
    DailyFee daily;
    FreeLoan free;
    const FeePolicy& paidView = daily;
    const FeePolicy& freeView = free;
    std::cout << "Daily cents: " << paidView.cents(3) << '\n';
    std::cout << "Free cents: " << freeView.cents(3) << '\n';
}
