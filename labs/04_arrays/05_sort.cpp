// Bubble sort: big numbers move to the right.
// Predict: what is the row after each round?
#include <iostream>
using namespace std;

int main() {
    int a[4] = {5, 2, 8, 1};
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3 - i; j++) {
            if (a[j] > a[j + 1]) swap(a[j], a[j + 1]);
        }
        cout << a[0] << a[1] << a[2] << a[3] << " ";
    }
    cout << endl;
    return 0;
}
