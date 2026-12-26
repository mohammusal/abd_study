// Bug hunt! This should change x to 8 and print 8.
// Read it first. What is wrong?
#include <iostream>
using namespace std;

int main() {
    int x = 3;
    int *p = nullptr;
    *p = 8;
    cout << x << endl;
    return 0;
}
