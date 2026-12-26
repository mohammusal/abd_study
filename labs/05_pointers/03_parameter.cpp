// A function gets an address, so it can change main's box.
// Predict: which one changes, x or y?
#include <iostream>
using namespace std;

void add(int *p, int n) {
    *p = *p + n;
    n = 0;
}

int main() {
    int x = 5, y = 3;
    add(&x, y);
    add(&x, y);
    cout << x << " " << y << endl;
    return 0;
}
