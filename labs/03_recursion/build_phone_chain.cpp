// Phone chain. School is closed tomorrow. You know the news.
// You call 2 friends. Each friend calls 2 more, and so on.
// After 3 rounds of calls, it should print "People who know: 15".
#include <iostream>
using namespace std;

int people(int rounds) {
    if (rounds == 0) return 0;
    int others = 0;
    // 1. Call people with rounds - 1. Put 2 times the answer in others.

    return 1 + others;
}

int main() {
    int rounds = 3;
    int all = 0;
    cout << "Rounds of calls: " << rounds << endl;

    // 2. Call people with rounds. Put the answer in all.

    cout << "People who know: " << all << endl;
    // 3. Print "Without you: " and all - 1.

    return 0;
}
