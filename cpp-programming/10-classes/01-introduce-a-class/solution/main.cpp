#include <iostream>
class VisitorCounter {
private:
    int visitors = 0;
public:
    void arrive() { visitors += 1; }
    int count() { return visitors; }
};
int main() {
    VisitorCounter morning;
    morning.arrive();
    morning.arrive();
    std::cout << "Morning: " << morning.count() << '\n';
    VisitorCounter evening;
    std::cout << "Evening: " << evening.count() << '\n';
}
