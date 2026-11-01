#include <iostream>
class VisitorCounter {
private:
    int visitors = 0;
public:
    void arrive() {
        // TODO (Task 2): Increase this counter's visitors by one.
    }
    int count() {
        // TODO (Task 1): Replace the temporary return with the stored visitor count.
        return -1;
    }
};
int main() {
    VisitorCounter morning;
    morning.arrive();
    morning.arrive();
    std::cout << "Morning: " << morning.count() << '\n';
    VisitorCounter evening;
    std::cout << "Evening: " << evening.count() << '\n';
}
