#include <iostream>
#include <sstream>
#include <string>
#include <vector>
struct Book {
    int id;
    std::string title;
    int pages;
    bool onLoan;
};
std::vector<Book> makeCatalog() {
    return {
        {101, "River Paths", 180, false},
        {102, "City Gardens", 240, true},
        {103, "Night Sky", 120, false}
    };
}
Book* findBook(std::vector<Book>& books, int id) {
    // TODO (Task 1): Insert a reference-loop search here; keep the null return for no match.
    return nullptr;
}
std::string labelFor(const Book* book) {
    // TODO (Task 2): Replace the temporary return with a null check and the book title.
    return "unfinished label";
}

int main() {
    std::vector<Book> catalog = makeCatalog();
    std::cout << std::boolalpha;
    for (std::size_t i = 0; i < catalog.size(); ++i) {
        const Book& book = catalog[i];
        std::cout << "Record " << i + 1 << ": " << book.id << " | "
                  << book.title << " | " << book.pages << " | " << book.onLoan << '\n';
    }
    Book* found = findBook(catalog, 102);
    std::cout << "Found id: " << (found == nullptr ? -1 : found->id) << '\n';
    std::cout << "Missing id: " << (findBook(catalog, 999) == nullptr) << '\n';
    std::cout << "Label: " << labelFor(&catalog[0]) << '\n';
    std::cout << "Missing label: " << labelFor(nullptr) << '\n';
}
