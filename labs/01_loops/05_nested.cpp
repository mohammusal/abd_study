// A loop inside a loop. The inner loop finishes for every row.
// Predict: draw the lines it will print.
#include <iostream>
using namespace std;

int main() {
    for (int row = 1; row <= 3; row++) {
        for (int col = 1; col <= row; col++) {
            cout << col;
        }
        cout << endl;
    }
    return 0;
}
