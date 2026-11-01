#include <iostream>
#include <string>
class Notebook {
private:
    std::string title;
public:
    Notebook(std::string text) : title(text) {}
    void rename(std::string text) {
        // TODO (Task 1): Assign text to this notebook's title here.
    }
    std::string name() const { return title; }
};
int main() {
    Notebook original("Recipes");
    Notebook copy = original;
    copy.rename("Weekend meals");
    std::cout << "Original: " << original.name() << '\n';
    std::cout << "Copy: " << copy.name() << '\n';
}
