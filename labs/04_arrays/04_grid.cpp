// Rows and columns: m[row][column].
// Predict: what is the sum after each row?
#include <iostream>
using namespace std;

int main() {
    int m[2][3] = {{1, 2, 3}, {4, 5, 6}};
    int sum = 0;
    for (int r = 0; r < 2; r++) {
        for (int c = 0; c < 3; c++) {
            sum += m[r][c];
        }
        cout << sum << " ";
    }
    cout << endl;
    return 0;
}
