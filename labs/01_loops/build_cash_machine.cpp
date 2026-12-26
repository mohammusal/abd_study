// Cash machine. The user has 3 tries to type the right PIN: 4321.
// It should print "Welcome", or "Card blocked" after 3 wrong tries.
#include <iostream>
using namespace std;

int main() {
    int secret = 4321;
    int pin = 0;
    int tries = 0;

    while (tries <= 3 && pin != secret) {
        cout << "PIN: ";
        tries++;
        // 1. Read the number into pin.

        // 2. If pin is wrong, print "Wrong" and a new line.

    }

    // 3. If pin is right, print "Welcome". If not, print "Card blocked".

    return 0;
}
