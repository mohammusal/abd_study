// An array is a row of boxes. The first box is number 0.
// Predict: what is in the 5 boxes?
#include <iostream>
using namespace std;

int main() {
    int a[5] = {4, 7};
    a[2] = a[0] + a[1];
    a[4] = a[2] - 1;
    for (int i = 0; i < 5; i++) {
        cout << a[i] << " ";
    }
    cout << endl;
    return 0;
}
