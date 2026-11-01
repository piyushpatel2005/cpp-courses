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
bool lendBook(std::vector<Book>& books, int id) {
    Book* book = findBook(books, id);
    if (book == nullptr || book->onLoan) return false;
    book->onLoan = true;
    return true;
}
bool returnBook(std::vector<Book>& books, int id) {
    Book* book = findBook(books, id);
    if (book == nullptr || !book->onLoan) return false;
    book->onLoan = false;
    return true;
}
int availableCount(const std::vector<Book>& books) {
    int count = 0;
    for (const Book& book : books) {
        if (!book.onLoan) ++count;
    }
    return count;
}
int pageTotal(const std::vector<Book>& books) {
    int total = 0;
    for (const Book& book : books) {
        total += book.pages;
    }
    return total;
}
std::string loanText(bool onLoan) {
    // TODO (Task 1): Replace the temporary return with the wording for this loan status.
    return "unfinished status";
}
std::string bookLine(const Book& book) {
    std::ostringstream text;
    // TODO (Task 2): Stream this book's fields and loanText into text here, without a newline.
    return text.str();
}
std::string summaryLine(const std::vector<Book>& books) {
    std::ostringstream text;
    // TODO (Task 3): Stream the summary into text here using size and the completed summary helpers.
    return text.str();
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
    std::vector<Book> lendingTrial = catalog;
    bool lent = lendBook(lendingTrial, 101);
    bool lentAgain = lendBook(lendingTrial, 101);
    bool lentMissing = lendBook(lendingTrial, 999);
    std::cout << "Lending: " << lent << ' ' << lentAgain << ' ' << lentMissing
              << " | on loan: " << lendingTrial[0].onLoan << '\n';
    std::vector<Book> returnTrial = catalog;
    bool returned = returnBook(returnTrial, 102);
    bool returnedAgain = returnBook(returnTrial, 102);
    bool returnedMissing = returnBook(returnTrial, 999);
    std::cout << "Returning: " << returned << ' ' << returnedAgain << ' ' << returnedMissing
              << " | on loan: " << returnTrial[1].onLoan << '\n';
    std::cout << "Available: " << availableCount(catalog) << '\n';
    std::cout << "Empty available: " << availableCount({}) << '\n';
    std::cout << "Pages: " << pageTotal(catalog) << '\n';
    std::cout << "Empty pages: " << pageTotal({}) << '\n';
    std::cout << "Statuses: " << loanText(false) << ' ' << loanText(true) << '\n';
    std::cout << "Row: " << bookLine(catalog[0]) << '\n';
    std::cout << "Overview: " << summaryLine(catalog) << '\n';
    std::cout << "Reading club library\n";
    for (const Book& book : catalog) {
        std::cout << bookLine(book) << '\n';
    }
    std::cout << summaryLine(catalog) << '\n';
}
