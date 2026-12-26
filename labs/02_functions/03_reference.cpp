// The & sign: the function uses the same box as main.
// Predict: what are x and y at the end?
#include <iostream>
using namespace std;

void swapBoth(int &a, int &b) {
    int keep = a;
    a = b;
    b = keep;
}

int main() {
    int x = 3, y = 8;
    swapBoth(x, y);
    cout << x << " " << y << endl;
    return 0;
}
