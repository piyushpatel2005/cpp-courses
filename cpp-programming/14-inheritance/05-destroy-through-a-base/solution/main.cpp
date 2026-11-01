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
        std::unique_ptr<Session> session = std::make_unique<ReadingSession>();
    }
    std::cout << "End\n";
}
