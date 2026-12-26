// One name, two functions. And h has a default value.
// Predict: which function runs each time?
#include <iostream>
using namespace std;

int area(int w, int h = 2) {
    return w * h;
}

double area(double r) {
    return r * 3.0;
}

int main() {
    cout << area(4, 5) << " ";
    cout << area(4) << " ";
    cout << area(1.5) << endl;
    return 0;
}
