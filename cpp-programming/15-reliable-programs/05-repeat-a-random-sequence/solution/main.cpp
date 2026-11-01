#include <iostream>
#include <random>
int main() {
    std::mt19937 first(41);
    std::mt19937 second(41);
    std::uniform_int_distribution<int> left(1, 1000000);
    std::uniform_int_distribution<int> right(1, 1000000);
    bool same = first == second;
    for (int i = 0; i < 6; ++i) {
        int a = left(first);
        int b = right(second);
        if (a != b) same = false;
    }
    std::mt19937 sampleEngine(19);
    std::uniform_int_distribution<int> sample(3, 8);
    int value = sample(sampleEngine);
    bool inRange = value >= 3 && value <= 8;
    std::cout << std::boolalpha;
    std::cout << "Repeatable: " << same << '\n';
    std::cout << "In range: " << inRange << '\n';
}
