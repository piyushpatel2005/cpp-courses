#include <iostream>
#include <string>
class Member {
    std::string name;
public:
    Member(std::string memberName) : name(memberName) {}
    std::string getName() const { return name; }
};
class Volunteer : public Member {
    int shift;
public:
    Volunteer(std::string memberName, int assignedShift)
        // TODO (Task 1): Replace the temporary base name with memberName.
        : Member("Unassigned"),
          // TODO (Task 2): Replace the temporary shift value with assignedShift.
          shift(0) {}
    int getShift() const { return shift; }
};
int main() {
    Volunteer helper("Mina", 2);
    std::cout << "Member: " << helper.getName() << '\n';
    std::cout << "Shift: " << helper.getShift() << '\n';
}
