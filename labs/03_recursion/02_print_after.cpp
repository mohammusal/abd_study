// Now it prints AFTER the call.
// Predict: which number is printed first?
#include <iostream>
using namespace std;

void up(int n) {
    if (n == 0) return;
    up(n - 1);
    cout << n << " ";
}

int main() {
    up(4);
    cout << "end" << endl;
    return 0;
}
