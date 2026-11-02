#include <iostream>
struct PageCount {
    int pages;
};
PageCount operator+(const PageCount& a, const PageCount& b) {
    // TODO (Task 1): Replace the temporary zero count with a new combined PageCount.
    return PageCount{0};
}
int main() {
    PageCount first{120};
    PageCount second{80};
    PageCount combined = first + second;
    std::cout << "Combined: " << combined.pages << '\n';
    std::cout << "Originals: " << first.pages << ' ' << second.pages << '\n';
}
