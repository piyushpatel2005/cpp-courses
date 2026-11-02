#include <iostream>
class Publication {
public:
    virtual ~Publication() = default;
};
class Magazine : public Publication {
public:
    int issue() const { return 7; }
};
int issueOrZero(const Publication* publication) {
    // TODO (Task 1): Replace the null initializer with a checked cast of publication; keep the guard.
    const Magazine* magazine = nullptr;
    if (magazine == nullptr) return 0;
    return magazine->issue();
}
int main() {
    Magazine magazine;
    Publication ordinary;
    std::cout << "Magazine issue: " << issueOrZero(&magazine) << '\n';
    std::cout << "Ordinary issue: " << issueOrZero(&ordinary) << '\n';
    std::cout << "Missing issue: " << issueOrZero(nullptr) << '\n';
}
