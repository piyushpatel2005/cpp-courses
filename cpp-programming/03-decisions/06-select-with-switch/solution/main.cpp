#include <iostream>
#include <string>

int main() {
    int sessionCode = 2;
    std::string session = "Pending";
    switch (sessionCode) {
        case 1:
            session = "Welcome desk";
            break;
        case 2:
            session = "Craft table";
            break;
        default:
            session = "Ask a volunteer";
            break;
    }
    std::cout << "Session: " << session << "\n";
    return 0;
}
