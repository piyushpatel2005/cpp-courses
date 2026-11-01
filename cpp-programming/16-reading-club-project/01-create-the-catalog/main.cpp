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
        // TODO (Task 1): Replace this temporary record with the River Paths row from the table.
        {0, "unfinished first", 0, false},
        // TODO (Task 2): Replace this temporary record with the City Gardens row from the table.
        {0, "unfinished second", 0, false},
        // TODO (Task 3): Replace this temporary record with the Night Sky row from the table.
        {0, "unfinished third", 0, false}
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
