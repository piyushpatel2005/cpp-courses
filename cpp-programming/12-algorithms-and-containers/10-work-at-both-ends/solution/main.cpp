#include <deque>
#include <iostream>
#include <string>
int main() {
    std::deque<std::string> jobs{"Sort", "Pack"};
    jobs.push_front("Inspect");
    jobs.push_back("Label");
    std::cout << "First: " << jobs.front() << '\n';
    std::cout << "Last: " << jobs.back() << '\n';
}
