#include <iostream>

int main() {
    bool registered = true;
    bool hasBadge = true;
    bool walkIn = false;
    bool ready = registered && hasBadge;
    bool eligible = registered || walkIn;
    bool needsRegistration = !registered;
    std::cout << std::boolalpha;
    std::cout << "Ready: " << ready << "\n";
    std::cout << "Eligible: " << eligible << "\n";
    std::cout << "Needs registration: " << needsRegistration << "\n";
    return 0;
}
