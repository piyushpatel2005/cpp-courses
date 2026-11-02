#include <iostream>
#include <string>
class Card {
public:
    virtual std::string kind() const { return "basic"; }
    virtual ~Card() = default;
};
class FamilyCard : public Card {
public:
    std::string kind() const override { return "family"; }
};
// TODO (Task 1): Change this parameter to a read-only Card reference to avoid slicing.
std::string inspect(Card card) {
    return card.kind();
}
int main() {
    FamilyCard card;
    std::cout << "Inspected: " << inspect(card) << '\n';
    std::cout << "Original: " << card.kind() << '\n';
}
