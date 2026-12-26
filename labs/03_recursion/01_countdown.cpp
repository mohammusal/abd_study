// A function that calls itself. It prints BEFORE the call.
// Predict: which numbers will it print?
#include <iostream>
using namespace std;

void down(int n) {
    if (n == 0) return;
    cout << n << " ";
    down(n - 1);
}

int main() {
    down(3);
    cout << "go" << endl;
    return 0;
}
