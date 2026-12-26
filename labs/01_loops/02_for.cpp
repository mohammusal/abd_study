// for: start, test and change are all on one line.
// Predict: what is sum after each round?
#include <iostream>
using namespace std;

int main() {
    int sum = 0;
    for (int i = 1; i <= 4; i++) {
        sum += i;
        cout << sum << " ";
    }
    cout << endl;
    return 0;
}
