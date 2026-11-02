#include <deque>
#include <iostream>
#include <string>
int main() {
    std::deque<std::string> jobs{"Sort", "Pack"};
    // TODO (Task 1): Insert Inspect at the front of jobs here.
    // TODO (Task 2): Insert Label at the back of jobs here.
    std::cout << "First: " << jobs.front() << '\n';
    std::cout << "Last: " << jobs.back() << '\n';
}
