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
    for (Book& book : books) {
        if (book.id == id) return &book;
    }
    return nullptr;
}
std::string labelFor(const Book* book) {
    if (book == nullptr) return "missing";
    return book->title;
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
