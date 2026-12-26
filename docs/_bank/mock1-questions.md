### Question 1

What does it print?

```cpp
int d = 2;
switch (d) {
    case 1: cout << "A";
    case 2: cout << "B";
    case 3: cout << "C"; break;
    default: cout << "D";
}
```

- **A.** `ABC`
- **B.** `BCD`
- **C.** `B`
- **D.** `BC`

### Question 2

What does it print?

```cpp
int s = 0;
for (int i = 10; i > 0; i -= 3) {
    s += i;
}
cout << s;
```

- **A.** `22`
- **B.** `4`
- **C.** `55`
- **D.** `21`

### Question 3

Which line has the error?

```cpp linenums="1"
void show(int n) {
    cout << n;
}
int main() {
    int x = show(5);
    cout << "end";
}
```

- **A.** Line 1
- **B.** Line 2
- **C.** Line 5
- **D.** Line 6

### Question 4

What does it print?

```cpp
int f(int n) {
    if (n <= 0) return 1;
    return n + f(n - 2);
}
int main() {
    cout << f(5);
}
```

- **A.** `6`
- **B.** `16`
- **C.** `9`
- **D.** `10`

### Question 5

What does it print?

```cpp
int a[4] = {3, 8, 1, 6};
int m = a[0];
for (int i = 1; i < 4; i++) {
    if (a[i] < m) m = a[i];
}
cout << m;
```

- **A.** `3`
- **B.** `8`
- **C.** `1`
- **D.** `2`

### Question 6

What does it print?

```cpp
int x = 2, y = 5;
int *p = &x, *q = &y;
*p = *q;
*q = 9;
cout << x << y;
```

- **A.** `29`
- **B.** `59`
- **C.** `99`
- **D.** `55`

### Question 7

What does it print?

```cpp
int x = 4;
int y = x++ + 2;
cout << x << y;
```

- **A.** `56`
- **B.** `57`
- **C.** `46`
- **D.** `47`

### Question 8

With `continue` this code printed `7`. Then `continue` was changed to `break`. What does it print now?

```cpp
int c = 0;
for (int i = 1; i <= 10; i++) {
    if (i % 3 == 0) break;
    c++;
}
cout << c;
```

- **A.** `7`
- **B.** `2`
- **C.** `10`
- **D.** `3`

### Question 9

What does it print?

```cpp
void f(int &a, int b) {
    a = b;
    b = a + 1;
    cout << b;
}
int main() {
    int x = 1, y = 4;
    f(x, y);
    cout << x << y;
}
```

- **A.** `544`
- **B.** `514`
- **C.** `545`
- **D.** `444`

### Question 10

What does it print?

```cpp
void f(int n) {
    if (n > 3) return;
    cout << n;
    f(n + 1);
    cout << n;
}
int main() {
    f(1);
}
```

- **A.** `123123`
- **B.** `123321`
- **C.** `112233`
- **D.** `123`

### Question 11

It must add column 1 and print `12`. What goes in the empty place?

```cpp
int m[3][2] = {{1, 2}, {3, 4}, {5, 6}};
int s = 0;
for (int i = 0; i < 3; i++) {
    s += ____;
}
cout << s;
```

- **A.** `m[i][1]`
- **B.** `m[i][0]`
- **C.** `m[i][i]`
- **D.** `m[1][i]`

### Question 12

What does it print?

```cpp
int a[4] = {2, 4, 6, 8};
int *p = &a[3];
p--;
cout << *p - 1 << *(p - 1);
```

- **A.** `44`
- **B.** `56`
- **C.** `74`
- **D.** `54`

### Question 13

What does it print?

```cpp
int n = 7;
if (n > 5 && n % 2 == 0) cout << "X";
else if (n > 5 || n == 0) cout << "Y";
else cout << "Z";
```

- **A.** `Y`
- **B.** `Z`
- **C.** `X`
- **D.** `XY`

### Question 14

Which line has the error?

```cpp linenums="1"
int i = 1;
while (i <= 3) {
    cout << i
    i++;
}
```

- **A.** Line 1
- **B.** Line 2
- **C.** Line 3
- **D.** Line 4

### Question 15

What does it print?

```cpp
int f(int x) {
    x += 3;
    return x;
}
int main() {
    int x = 2;
    f(x);
    cout << x << f(x);
}
```

- **A.** `25`
- **B.** `22`
- **C.** `28`
- **D.** `55`

### Question 16

What does every recursive function need?

- **A.** A loop inside it
- **B.** A variable at the top of the file
- **C.** A stop, so the calls can end
- **D.** Two or more inputs

### Question 17

Which line has the error?

```cpp linenums="1"
int a[3];
int b = 4;
a = {1, 2, 3};
cout << b;
```

- **A.** Line 1
- **B.** Line 2
- **C.** Line 3
- **D.** Line 4

### Question 18

What does `delete p;` do?

- **A.** It puts 0 in the box
- **B.** It ends the program
- **C.** It gives the memory back
- **D.** It removes the name `p`

### Question 19

What does it print?

```cpp
int a = 17, b = 5;
cout << a / b << a % b << a / 2.0;
```

- **A.** `3.428.5`
- **B.** `238.5`
- **C.** `328.5`
- **D.** `328`

### Question 20

What does it print?

```cpp
for (int i = 1; i <= 3; i++) {
    for (int j = 3; j >= i; j--) {
        cout << "*";
    }
    cout << i;
}
```

- **A.** `1***2**3*`
- **B.** `***1**2*3`
- **C.** `***1***2***3`
- **D.** `*1**2***3`

### Question 21

A function starts with `char up(char c)` and ends with `return c + 1;`. What is the data type of `up('A')`?

- **A.** `bool`
- **B.** `char`
- **C.** `int`
- **D.** `string`

### Question 22

What does it print?

```cpp
int f(int a, int b) {
    if (b == 0) return a;
    return f(b, a % b);
}
int main() {
    cout << f(12, 18);
}
```

- **A.** `12`
- **B.** `6`
- **C.** `0`
- **D.** `18`

### Question 23

What does it print?

```cpp
int a[5] = {5, 1, 4};
cout << a[a[1]] << a[4] << a[2];
```

- **A.** `101`
- **B.** `504`
- **C.** `144`
- **D.** `104`

### Question 24

`int a[3]; int *p = a;` What is the data type of `p + 1`?

- **A.** `char`
- **B.** `int *`
- **C.** `double`
- **D.** `int`

### Question 25

What is the data type of `7 / 2 * 1.5`?

- **A.** `float`
- **B.** `bool`
- **C.** `int`
- **D.** `double`

### Question 26

What does it print?

```cpp
int n = 5;
do {
    n--;
    if (n == 3) continue;
    cout << n;
} while (n > 1);
```

- **A.** `4321`
- **B.** `421`
- **C.** `4`
- **D.** `42`

### Question 27

`big` must give the bigger number. The program must print `97`. What goes in the empty place?

```cpp
int big(int a, int b) {
    if (____) return a;
    return b;
}
int main() {
    cout << big(4, 9) << big(7, 2);
}
```

- **A.** `a == b`
- **B.** `a < b`
- **C.** `a > b`
- **D.** `b > 0`

### Question 28

This code printed `21`. Then the line `f(n - 1);` was written two times. What does it print now?

```cpp
void f(int n) {
    if (n < 1) return;
    cout << n;
    f(n - 1);
    f(n - 1);
}
int main() {
    f(2);
}
```

- **A.** `2121`
- **B.** `2211`
- **C.** `211`
- **D.** `21`

### Question 29

What does it print?

```cpp
void f(int b[], int n) {
    b[0] = n;
    n = 0;
}
int main() {
    int a[2] = {1, 2};
    int n = 7;
    f(a, n);
    cout << a[0] << n;
}
```

- **A.** `17`
- **B.** `10`
- **C.** `77`
- **D.** `70`

### Question 30

What does it print?

```cpp
int x = 3;
int *p = &x;
int y = *p;
y++;
cout << x << y;
```

- **A.** `43`
- **B.** `34`
- **C.** `33`
- **D.** `44`

### Question 31

It must print `54321`. What goes in the empty place?

```cpp
for (int i = 5; ____; i--) {
    cout << i;
}
```

- **A.** `i < 0`
- **B.** `i > 1`
- **C.** `i >= 0`
- **D.** `i > 0`

### Question 32

What does it print?

```cpp
int f(int a, int b = 2) {
    return a * b;
}
int main() {
    cout << f(3) + f(3, 3) << f(f(2));
}
```

- **A.** `188`
- **B.** `154`
- **C.** `698`
- **D.** `158`

### Question 33

What does it print?

```cpp
void f(int n) {
    if (n == 0) return;
    f(n / 2);
    cout << n % 2;
}
int main() {
    f(6);
}
```

- **A.** `110`
- **B.** `011`
- **C.** `10`
- **D.** `136`

### Question 34

`double m[2][3];` What is the data type of `m[0][1]`?

- **A.** `float`
- **B.** `char`
- **C.** `double`
- **D.** `int`

### Question 35

What does it print?

```cpp
void f(int *p) {
    p[1] = 0;
}
int main() {
    int a[3] = {7, 8, 9};
    f(a);
    f(a + 1);
    cout << a[0] << a[1] << a[2];
}
```

- **A.** `789`
- **B.** `000`
- **C.** `709`
- **D.** `700`

### Question 36

What does it print?

```cpp
int i = 1;
while (i < 20) {
    i *= 3;
}
cout << i;
```

- **A.** `20`
- **B.** `3`
- **C.** `9`
- **D.** `27`

### Question 37

This code printed `111`. Then `static` was added. What does it print now?

```cpp
void f() {
    static int n = 0;
    n++;
    cout << n;
}
int main() {
    f();
    f();
    f();
}
```

- **A.** `123`
- **B.** `333`
- **C.** `111`
- **D.** `012`

### Question 38

It must print `6`. What goes in the empty place?

```cpp
int f(int n) {
    if (n == 0) return ____;
    return n * f(n - 1);
}
int main() {
    cout << f(3);
}
```

- **A.** `3`
- **B.** `n`
- **C.** `0`
- **D.** `1`

### Question 39

What does it print?

```cpp
char s[] = "level";
int i = 0;
while (s[i] != 'v') i++;
cout << i << s[i + 1];
```

- **A.** `2v`
- **B.** `3e`
- **C.** `2e`
- **D.** `2l`

### Question 40

Which line has the error?

```cpp linenums="1"
int x = 5;
double d = 2.5;
int *p = &d;
cout << x << *p;
```

- **A.** Line 1
- **B.** Line 2
- **C.** Line 3
- **D.** Line 4
