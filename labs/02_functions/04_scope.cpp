// Two boxes with the same name: one outside, one inside show().
// Predict: which x is printed each time?
#include <iostream>
using namespace std;

int x = 1;

void show() {
    int x = 5;
    x++;
    cout << x << " ";
}

int main() {
    show();
    x++;
    cout << x << " ";
    show();
    cout << x << endl;
    return 0;
}
