// continue skips one round. break leaves the loop.
// Predict: which numbers will it print?
#include <iostream>
using namespace std;

int main() {
    for (int i = 1; i <= 6; i++) {
        if (i == 3) {
            continue;
        }
        if (i == 5) {
            break;
        }
        cout << i << " ";
    }
    cout << endl;
    return 0;
}
