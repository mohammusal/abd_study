// A pointer can walk along an array.
// Predict: which box does p point to?
#include <iostream>
using namespace std;

int main() {
    int a[4] = {10, 20, 30, 40};
    int *p = a;
    cout << *p << " ";
    p += 2;
    cout << *p << " " << *(p + 1) << " " << *p + 1 << endl;
    return 0;
}
