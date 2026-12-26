// A pointer keeps an address. *p opens the box at that address.
// Predict: what is x after each line?
#include <iostream>
using namespace std;

int main() {
    int x = 5;
    int *p = &x;
    *p = *p + 2;
    cout << x << " " << *p << " ";
    x = 20;
    cout << *p << endl;
    return 0;
}
