#include <iostream>
class Attendance {
private:
    int adults;
    int children;
public:
    Attendance(int grownups, int younger) : adults(grownups), children(younger) {}
    friend int headcount(const Attendance& attendance);
};
int headcount(const Attendance& attendance) {
    return attendance.adults + attendance.children;
}
int main() {
    const Attendance group(12, 7);
    std::cout << "Headcount: " << headcount(group) << '\n';
}
