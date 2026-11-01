#include <iostream>
#include <string>
template <typename T>
class Holder {
    T value;
public:
    Holder(T initial) : value(initial) {}
    T get() const {
        // TODO (Task 1): Replace the temporary T{} return with the stored value.
        return T{};
    }
    void set(T replacement) {
        // TODO (Task 2): Assign replacement to the stored value here.
    }
    T inspect() const { return value; }
};
int main() {
    Holder<int> count(8);
    std::cout << "Stored: " << count.get() << '\n';
    Holder<std::string> title("Old");
    title.set("New");
    std::cout << "Changed: " << title.inspect() << '\n';
}
