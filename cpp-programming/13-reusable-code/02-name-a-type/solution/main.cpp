#include <iostream>
#include <string>
#include <vector>
using ReadingList = std::vector<std::string>;
ReadingList makeList() {
    return {"River", "Garden", "Trail"};
}
std::string firstTitle(const ReadingList& titles) {
    return titles.empty() ? "none" : titles.front();
}
int main() {
    ReadingList titles = makeList();
    std::cout << "Count: " << titles.size() << '\n';
    ReadingList sample = {"Harbor", "Orchard"};
    std::cout << "First: " << firstTitle(sample) << '\n';
    ReadingList empty;
    std::cout << "Empty first: " << firstTitle(empty) << '\n';
}
