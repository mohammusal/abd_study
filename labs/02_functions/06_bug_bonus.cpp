// Bug hunt! This should add 5 points and print 15.
// Read it first. What is wrong?
#include <iostream>
using namespace std;

void addBonus(int score) {
    score += 5;
}

int main() {
    int score = 10;
    addBonus(score);
    cout << score << endl;
    return 0;
}
