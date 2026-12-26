// A copy: the function gets its own box.
// Predict: does n change in main?
#include <iostream>
using namespace std;

void addTen(int n) {
    n = n + 10;
    cout << "in " << n << endl;
}

int main() {
    int n = 5;
    addTen(n);
    cout << "main " << n << endl;
    return 0;
}
