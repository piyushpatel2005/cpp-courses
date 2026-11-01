#include <iostream>
class Session {
public:
    ~Session() {
        // TODO (Task 1): Print Session closed and a newline from this destructor.
    }
};
int main() {
    {
        Session session;
        std::cout << "Working\n";
    }
    std::cout << "After block\n";
}
