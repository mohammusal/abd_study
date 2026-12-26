// while: test first, then do the body.
// Predict: which numbers will it print? What is i at the end?
#include <iostream>
using namespace std;

int main() {
    int i = 1;
    while (i <= 5) {
        cout << i << " ";
        i += 2;
    }
    cout << "end " << i << endl;
    return 0;
}
