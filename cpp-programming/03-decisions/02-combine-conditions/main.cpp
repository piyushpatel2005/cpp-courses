#include <iostream>

int main() {
    bool registered = true;
    bool hasBadge = true;
    bool walkIn = false;
    // TODO (Task 1): Replace the temporary value by combining registration and badge status with AND.
    bool ready = false;
    // TODO (Task 2): Replace the temporary value by combining registration and walk-in status with OR.
    bool eligible = false;
    // TODO (Task 3): Replace the temporary value with NOT applied to registered.
    bool needsRegistration = true;
    std::cout << std::boolalpha;
    std::cout << "Ready: " << ready << "\n";
    std::cout << "Eligible: " << eligible << "\n";
    std::cout << "Needs registration: " << needsRegistration << "\n";
    return 0;
}
