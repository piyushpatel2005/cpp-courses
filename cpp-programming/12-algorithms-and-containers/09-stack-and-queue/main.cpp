#include <iostream>
#include <stack>
#include <queue>
int main() {
    std::stack<int> undo;
    undo.push(3);
    undo.push(7);
    // TODO (Task 1): Pop the newest item from undo here.
    std::cout << "Undo next: " << (undo.empty() ? -1 : undo.top()) << '\n';
    std::queue<int> waiting;
    waiting.push(3);
    waiting.push(7);
    // TODO (Task 2): Pop the oldest item from waiting here.
    std::cout << "Waiting next: " << (waiting.empty() ? -1 : waiting.front()) << '\n';
}
