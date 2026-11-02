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

int main() {
    std::vector<Book> catalog = makeCatalog();
    std::cout << std::boolalpha;
    for (std::size_t i = 0; i < catalog.size(); ++i) {
        const Book& book = catalog[i];
        std::cout << "Record " << i + 1 << ": " << book.id << " | "
                  << book.title << " | " << book.pages << " | " << book.onLoan << '\n';
    }
}
