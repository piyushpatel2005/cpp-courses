#include <iostream>
#include <string>
#include <vector>
using ReadingList = std::vector<std::string>;
ReadingList makeList() {
    // TODO (Task 1): Replace the temporary empty list with the three requested titles.
    return {};
}
std::string firstTitle(const ReadingList& titles) {
    // TODO (Task 2): Replace the temporary return with empty-list handling and the first title.
    return "unfinished";
}
int main() {
    ReadingList titles = makeList();
    std::cout << "Count: " << titles.size() << '\n';
    ReadingList sample = {"Harbor", "Orchard"};
    std::cout << "First: " << firstTitle(sample) << '\n';
    ReadingList empty;
    std::cout << "Empty first: " << firstTitle(empty) << '\n';
}
