#include <iostream>
#include <string>
template <typename T>
class Holder {
    T value;
public:
    Holder(T initial) : value(initial) {}
    T get() const { return value; }
    void set(T replacement) { value = replacement; }
    T inspect() const { return value; }
};
int main() {
    Holder<int> count(8);
    std::cout << "Stored: " << count.get() << '\n';
    Holder<std::string> title("Old");
    title.set("New");
    std::cout << "Changed: " << title.inspect() << '\n';
}
