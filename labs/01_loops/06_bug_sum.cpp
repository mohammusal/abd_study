// BUG HUNT: this should add 1 + 2 + 3 + 4 + 5.
// Predict: what should it print? Then run it and compare.
#include <iostream>
using namespace std;

int main() {
    int sum = 0;
    int i;
    for (i = 1; i <= 5; i++);
    {
        sum += i;
    }
    cout << sum << endl;
    return 0;
}
