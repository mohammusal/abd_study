// Shop bill. Shoes cost 150 and a shirt costs 50. Today you save 10%.
// It should print "You save 20" and "Pay 180".
#include <iostream>
using namespace std;

double discount(double price) {
    double part = 10 / 100;
    return price * part;
}

int main() {
    double shoes = 150, shirt = 50;
    cout << "Shoes " << shoes << ", shirt " << shirt << endl;

    double total = shoes;
    // 1. Add shirt to total.

    cout << "Total " << total << endl;

    double save = 0;
    // 2. Call discount with total. Put the answer in save.

    cout << "You save " << save << endl;
    // 3. Print "Pay " and total - save.

    return 0;
}
