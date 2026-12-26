// new makes a box. delete gives it back.
// Predict: p and q point to the same box. What is printed?
#include <iostream>
using namespace std;

int main() {
    int *p = new int(5);
    int *q = p;
    *q = 9;
    cout << *p << " ";
    delete p;
    int *r = new int[3]{1, 2, 3};
    cout << r[0] + r[2] << endl;
    delete[] r;
    return 0;
}
