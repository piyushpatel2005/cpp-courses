#include <algorithm>
#include <iostream>
#include <vector>
int main() {
    std::vector<int> pages{40, 120, 200, 80, 150};
    auto substantial = std::count_if(pages.begin(), pages.end(),
        [](int count) { return count >= 120; });
    std::cout << "Long books: " << substantial << '\n';
}
