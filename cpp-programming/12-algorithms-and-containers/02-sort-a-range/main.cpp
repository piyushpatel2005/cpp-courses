#include <algorithm>
#include <iostream>
#include <vector>

// Return true when the first value should come earlier.
bool smallerFirst(int left, int right) {
    return left < right;
}

int main() {
    std::vector<int> prices{450, 120, 300, 120};
    // TODO (Task 1): Sort the full prices range using smallerFirst as the third argument.
    std::cout << "Prices:";
    for (int cents : prices) { std::cout << ' ' << cents; }
    std::cout << '\n';
}
