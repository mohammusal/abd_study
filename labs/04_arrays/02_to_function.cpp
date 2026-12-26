// An array goes to a function. It is NOT copied.
// Predict: does the array in main change?
#include <iostream>
using namespace std;

void doubleAll(int b[], int size) {
    for (int i = 0; i < size; i++) {
        b[i] = b[i] * 2;
    }
}

int main() {
    int a[3] = {1, 5, 9};
    doubleAll(a, 3);
    cout << a[0] << " " << a[1] << " " << a[2] << endl;
    return 0;
}
