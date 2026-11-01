#include <iostream>

int main() {
    int tags = 29;
    int perBundle = 6;
    int bundles = tags / perBundle;
    int loose = tags % perBundle;
    std::cout << "Bundles: " << bundles << "\n";
    std::cout << "Loose tags: " << loose << "\n";
    return 0;
}
