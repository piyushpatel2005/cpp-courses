#include <iostream>
#include <string>
bool splitEvenly(int items, int people, int& each) {
    if (items < 0 || people <= 0) return false;
    if (items % people != 0) return false;
    // TODO (Task 1): Replace this temporary return: store the quotient in each, then report success.
    return false;
}
std::string statusText(bool success) {
    // TODO (Task 2): Replace the temporary return with the message for the success status.
    return "unfinished";
}
int main() {
    int each = -1;
    bool success = splitEvenly(18, 3, each);
    std::cout << std::boolalpha;
    std::cout << "Split: " << success << ' ' << each << '\n';
    int preserved = 99;
    bool rejected = splitEvenly(18, 0, preserved);
    std::cout << "Rejected: " << rejected << ' ' << preserved << '\n';
    std::cout << "Status: " << statusText(false) << ' ' << statusText(true) << '\n';
}
