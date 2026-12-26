// Each call waits for the smaller call.
// Predict: what does fact(4) give back?
#include <iostream>
using namespace std;

int fact(int n) {
    if (n <= 1) return 1;
    int small = fact(n - 1);
    return n * small;
}

int main() {
    cout << fact(4) << endl;
    return 0;
}
