// Coldest day. An array has the temperature of 7 days.
// It should print "Lowest 5 on day 4".
#include <iostream>
using namespace std;

int main() {
    int temp[7] = {12, 9, 14, 5, 8, 11, 7};
    int low = 0;
    int day = 0;

    cout << "Day " << day + 1 << " is " << temp[day] << endl;
    cout << "Week: ";
    for (int i = 0; i < 7; i++) {
        // 1. Print temp[i] and a space.

        // 2. If temp[i] is less than low, keep it in low. Keep i in day.

    }
    cout << endl;

    cout << "Lowest " << low;
    // 3. Print " on day " and day + 1.

    cout << endl;
    return 0;
}
