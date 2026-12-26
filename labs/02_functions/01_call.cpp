// A function call: the inputs go in, one value comes back.
// Predict: what are the three numbers?
#include <iostream>
using namespace std;

int add(int a, int b) {
    int sum = a + b;
    return sum;
}

int main() {
    int x = add(2, 3);
    int y = add(x, 4);
    cout << x << " " << y << " " << add(y, y) << endl;
    return 0;
}
