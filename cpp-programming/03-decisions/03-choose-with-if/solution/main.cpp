#include <iostream>
#include <string>

int main() {
    int chairs = 8;
    std::string notice = "Enough chairs";
    if (chairs < 10) {
        notice = "Bring more chairs";
    }
    std::cout << notice << "\n";
    return 0;
}
