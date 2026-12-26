// Text in a char array has a hidden end mark: '\0'.
// Predict: how many letters, and how many boxes?
#include <iostream>
using namespace std;

int main() {
    char s[] = "Hello";
    int n = 0;
    while (s[n] != '\0') {
        n++;
    }
    cout << n << " " << sizeof(s) << endl;
    s[2] = '\0';
    cout << s << endl;
    return 0;
}
