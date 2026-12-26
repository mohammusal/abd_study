// Bug hunt! This should find the biggest number: 9.
// Read it first. What is wrong?
#include <iostream>
using namespace std;

int main() {
    int a[4] = {3, 9, 2, 7};
    int big = a[0];
    for (int i = 1; i <= 4; i++) {
        if (a[i] > big) big = a[i];
    }
    cout << big << endl;
    return 0;
}
