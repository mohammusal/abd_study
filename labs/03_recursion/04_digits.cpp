// n % 10 is the last digit. n / 10 is the rest.
// Predict: what is the sum of the digits?
#include <iostream>
using namespace std;

int digitSum(int n) {
    if (n < 10) return n;
    return n % 10 + digitSum(n / 10);
}

int main() {
    cout << digitSum(472) << endl;
    return 0;
}
