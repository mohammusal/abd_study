// do-while: do the body first, then test.
// Predict: i starts at 8. Does the body run?
#include <iostream>
using namespace std;

int main() {
    int i = 8;
    do {
        cout << i << " ";
        i++;
    } while (i <= 5);
    cout << "end " << i << endl;
    return 0;
}
