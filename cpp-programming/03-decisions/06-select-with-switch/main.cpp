#include <iostream>
#include <string>

int main() {
    int sessionCode = 2;
    std::string session = "Pending";
    switch (sessionCode) {
        case 1:
            session = "Welcome desk";
            break;
        // TODO (Task 1): Add case 2 here, assigning the craft session and ending with break.
        default:
            session = "Ask a volunteer";
            break;
    }
    std::cout << "Session: " << session << "\n";
    return 0;
}
