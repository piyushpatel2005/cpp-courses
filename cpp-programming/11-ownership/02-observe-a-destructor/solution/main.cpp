#include <iostream>
class Session {
public:
    ~Session() { std::cout << "Session closed\n"; }
};
int main() {
    {
        Session session;
        std::cout << "Working\n";
    }
    std::cout << "After block\n";
}
