#include <iostream>
#include <memory>
class Session {
public:
    virtual ~Session() { std::cout << "Base cleanup\n"; }
};
class ReadingSession : public Session {
public:
    ~ReadingSession() override { std::cout << "Reading cleanup\n"; }
};
int main() {
    std::cout << "Begin\n";
    {
        // TODO (Task 1): Replace the null initializer with ownership of a new ReadingSession.
        std::unique_ptr<Session> session = nullptr;
    }
    std::cout << "End\n";
}
