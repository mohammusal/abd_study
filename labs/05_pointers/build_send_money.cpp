// Send money. You have 100 and Sami has 20. You send him 30.
// It should print "After: you 70, Sami 50".
#include <iostream>
using namespace std;

void sendMoney(int *from, int *to, int amount) {
    cout << "Sami had " << *to << endl;
    int money = *from;
    money = money - amount;
    // 1. Add amount to the box that to points to.

}

int main() {
    int you = 100, sami = 20;
    cout << "Before: you " << you << ", Sami " << sami << endl;

    // 2. Call sendMoney. Send 30 from you to sami.

    // 3. Print "After: you " and you, then ", Sami " and sami.

    return 0;
}
