// Bug hunt! This should add 4 + 3 + 2 + 1 and print 10.
// Read it first. What is missing?
#include <iostream>
using namespace std;

int sum(int n) {
    return n + sum(n - 1);
}

int main() {
    cout << sum(4) << endl;
    return 0;
}
