#include <iostream>
#include <stack>
#include <queue>
int main() {
    std::stack<int> undo;
    undo.push(3);
    undo.push(7);
    undo.pop();
    std::cout << "Undo next: " << (undo.empty() ? -1 : undo.top()) << '\n';
    std::queue<int> waiting;
    waiting.push(3);
    waiting.push(7);
    waiting.pop();
    std::cout << "Waiting next: " << (waiting.empty() ? -1 : waiting.front()) << '\n';
}
