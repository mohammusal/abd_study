### Question 1

What does it print?

```cpp
int a = 2, b = 3;
a += b;
b = a - b;
a -= b;
cout << a << b;
```

- **A.** `32`
- **B.** `33`
- **C.** `23`
- **D.** `52`

### Question 2

What does it print?

```cpp
for (int i = 1, j = 10; i < j; i++, j -= 2) {
    cout << j - i << " ";
}
```

- **A.** `9 8 7`
- **B.** `9 6 3 0`
- **C.** `10 8 6`
- **D.** `9 6 3`

### Question 3

What does it print?

```cpp
int x = 3;
int f() {
    x++;
    return x;
}
int main() {
    int a = f();
    int x = 10;
    cout << a << x << f();
}
```

- **A.** `4104`
- **B.** `41011`
- **C.** `3105`
- **D.** `4105`

### Question 4

What does it print?

```cpp
int f(int a, int b) {
    if (b == 0) return 0;
    return a + f(a, b - 1);
}
int main() {
    cout << f(6, 4);
}
```

- **A.** `1296`
- **B.** `10`
- **C.** `18`
- **D.** `24`

### Question 5

`int a[10];` What is the last box?

- **A.** `a[10]`
- **B.** `a[9]`
- **C.** `a[0]`
- **D.** `a[11]`

### Question 6

What does it print?

```cpp
int a[5] = {1, 2, 3, 4, 5};
int *p = a;
int s = 0;
while (p < a + 5) {
    s += *p;
    p += 2;
}
cout << s;
```

- **A.** `4`
- **B.** `6`
- **C.** `15`
- **D.** `9`

### Question 7

What is the data type of `'a' < 'b'`?

- **A.** `bool`
- **B.** `int`
- **C.** `string`
- **D.** `char`

### Question 8

This code printed `024`. Then `i += 2` was changed to `i += 3`. What does it print now?

```cpp
for (int i = 0; i < 6; i += 3) {
    cout << i;
}
```

- **A.** `036`
- **B.** `35`
- **C.** `03`
- **D.** `024`

### Question 9

What does it print?

```cpp
void f(int &a, int &b) {
    a = a + b;
    b = a - b;
    a = a - b;
}
int main() {
    int x = 3, y = 9;
    f(x, y);
    cout << x << y;
}
```

- **A.** `123`
- **B.** `99`
- **C.** `39`
- **D.** `93`

### Question 10

It must print `10`. What goes in the empty place?

```cpp
int f(int n) {
    if (n == 0) return 0;
    return ____;
}
int main() {
    cout << f(4);
}
```

- **A.** `n * f(n - 1)`
- **B.** `n + f(n - 2)`
- **C.** `1 + f(n - 1)`
- **D.** `n + f(n - 1)`

### Question 11

Which line has the error?

```cpp linenums="1"
int n = 3;
char s[3] = "cat";
cout << s;
cout << n;
```

- **A.** Line 1
- **B.** Line 2
- **C.** Line 3
- **D.** Line 4

### Question 12

Which line has the error?

```cpp linenums="1"
int *p = new int(4);
cout << *p;
delete *p;
cout << "end";
```

- **A.** Line 1
- **B.** Line 2
- **C.** Line 3
- **D.** Line 4

### Question 13

What does it print?

```cpp
double d = 7.9;
int k = d;
k += 'B' - 'A';
cout << k;
```

- **A.** `8`
- **B.** `8.9`
- **C.** `7`
- **D.** `9`

### Question 14

What does it print?

```cpp
int x = 20;
while (x > 5) {
    x /= 2;
    if (x % 2 == 0) continue;
    cout << x;
}
```

- **A.** `5`
- **B.** `52`
- **C.** `105`
- **D.** `10`

### Question 15

What does it print?

```cpp
int f(int a) {
    if (a % 2 == 0) return a / 2;
    return 3 * a + 1;
}
int main() {
    cout << f(f(f(5)));
}
```

- **A.** `16`
- **B.** `4`
- **C.** `8`
- **D.** `2`

### Question 16

What does it print?

```cpp
void f(char c) {
    if (c > 'D') return;
    f(c + 1);
    cout << c;
}
int main() {
    f('A');
}
```

- **A.** `ABCD`
- **B.** `D`
- **C.** `DCBA`
- **D.** `EDCBA`

### Question 17

What does it print?

```cpp
int a[6] = {1};
for (int i = 1; i < 6; i++) {
    a[i] = a[i - 1] * 2;
}
cout << a[5];
```

- **A.** `10`
- **B.** `16`
- **C.** `64`
- **D.** `32`

### Question 18

What does it print?

```cpp
int x = 6;
int *p = &x;
x = x + 2;
*p = *p / 4;
cout << x << *p;
```

- **A.** `62`
- **B.** `22`
- **C.** `82`
- **D.** `11`

### Question 19

What does it print?

```cpp
cout << 3 + 4 * 2 - 9 / 2;
```

- **A.** `1`
- **B.** `6.5`
- **C.** `10`
- **D.** `7`

### Question 20

Which line has the error?

```cpp linenums="1"
int s = 0;
for (int i = 0, i < 4, i++) {
    s += i;
}
cout << s;
```

- **A.** Line 1
- **B.** Line 2
- **C.** Line 3
- **D.** Line 5

### Question 21

Which line has the error?

```cpp linenums="1"
int area(int w, h) {
    return w * h;
}
int main() {
    cout << area(2, 3);
}
```

- **A.** Line 1
- **B.** Line 2
- **C.** Line 4
- **D.** Line 5

### Question 22

What does it print?

```cpp
void f(int n) {
    if (n == 0) return;
    if (n % 2 == 1) cout << n;
    f(n - 1);
    if (n % 2 == 0) cout << n;
}
int main() {
    f(4);
}
```

- **A.** `4321`
- **B.** `1234`
- **C.** `3142`
- **D.** `3124`

### Question 23

It must print `987`. What goes in the empty place?

```cpp
int a[3] = {7, 8, 9};
for (int i = 0; i < 3; i++) {
    cout << a[____];
}
```

- **A.** `i - 2`
- **B.** `i`
- **C.** `2 - i`
- **D.** `3 - i`

### Question 24

What does it print?

```cpp
int a[3] = {4, 5, 6};
int *p = a;
++*p;
cout << *p;
++p;
cout << *p;
```

- **A.** `46`
- **B.** `56`
- **C.** `55`
- **D.** `45`

### Question 25

What does it print?

```cpp
int a = 4;
cout << (a > 2) << (a == 5) << !(a < 4);
```

- **A.** `111`
- **B.** `truefalsetrue`
- **C.** `101`
- **D.** `100`

### Question 26

What does it print?

```cpp
int n = 1234, r = 0;
while (n > 0) {
    r = r * 10 + n % 10;
    n /= 10;
}
cout << r;
```

- **A.** `10`
- **B.** `432`
- **C.** `4321`
- **D.** `1234`

### Question 27

What does a `void` function give back?

- **A.** Only text
- **B.** Any type you want
- **C.** Nothing
- **D.** The number 0

### Question 28

What does it print?

```cpp
int f(int n) {
    if (n == 1) return 1;
    return f(n - 1) * 2 + 1;
}
int main() {
    cout << f(4);
}
```

- **A.** `8`
- **B.** `15`
- **C.** `7`
- **D.** `31`

### Question 29

What does it print?

```cpp
int m[2][3] = {{1, 0, 2}, {0, 3, 0}};
int z = 0;
for (int r = 0; r < 2; r++) {
    for (int c = 0; c < 3; c++) {
        if (m[r][c] == 0) z += r;
    }
}
cout << z;
```

- **A.** `3`
- **B.** `2`
- **C.** `6`
- **D.** `0`

### Question 30

`int x = 5; int *p = &x;` Which one is the same box as `x`?

- **A.** `*p`
- **B.** `p`
- **C.** `&x`
- **D.** `&p`

### Question 31

It must print `1234`. What goes in the empty place?

```cpp
int i = 0;
while (i < 4) {
    ____
}
```

- **A.** `i++; cout << i;`
- **B.** `cout << i++;`
- **C.** `cout << ++i + 1;`
- **D.** `cout << i; i++;`

### Question 32

`last` must give the last digit. The program must print `80`. What goes in the empty place?

```cpp
int last(int n) {
    return ____;
}
int main() {
    cout << last(358) << last(40);
}
```

- **A.** `n % 100`
- **B.** `n % 10`
- **C.** `n - 10`
- **D.** `n / 10`

### Question 33

What does it print?

```cpp
int f(int n) {
    if (n < 10) return 1;
    return 1 + f(n / 10);
}
int main() {
    cout << f(5072);
}
```

- **A.** `3`
- **B.** `4`
- **C.** `14`
- **D.** `5`

### Question 34

What does it print?

```cpp
int a[5] = {3, 1, 3, 2, 3};
int c = 0;
for (int i = 0; i < 5; i++) {
    if (a[i] == a[0]) c++;
}
cout << c;
```

- **A.** `3`
- **B.** `5`
- **C.** `9`
- **D.** `2`

### Question 35

What does it print?

```cpp
void f(int *a, int b) {
    *a = b;
    b = 100;
    cout << *a;
}
int main() {
    int x = 1, y = 2;
    f(&x, y);
    cout << x << y;
}
```

- **A.** `212`
- **B.** `10022`
- **C.** `22100`
- **D.** `222`

### Question 36

What does it print?

```cpp
int c = 0;
for (int i = 0; i < 3; i++) {
    for (int j = 0; j < i; j++) {
        c++;
    }
}
cout << c;
```

- **A.** `2`
- **B.** `6`
- **C.** `3`
- **D.** `9`

### Question 37

What does it print?

```cpp
int f(int a) { return a; }
int f(int a, int b) { return a + b; }
int f(int a, int b, int c) { return a * b * c; }
int main() {
    cout << f(2, 3) << f(4) << f(2, 2, 3);
}
```

- **A.** `547`
- **B.** `6412`
- **C.** `5412`
- **D.** `21`

### Question 38

`f(5)` calls `f(4)`. Which call finishes first?

- **A.** No call finishes
- **B.** `f(4)`
- **C.** `f(5)`
- **D.** Both at the same time

### Question 39

What does it print?

```cpp
int a[5] = {1, 2, 3, 4, 5};
for (int i = 0; i < 2; i++) {
    int t = a[i];
    a[i] = a[4 - i];
    a[4 - i] = t;
}
cout << a[0] << a[1] << a[2] << a[3] << a[4];
```

- **A.** `54321`
- **B.** `52341`
- **C.** `12345`
- **D.** `54345`

### Question 40

`int *p = &x;` What is the data type of `*p + 0.5`?

- **A.** `float`
- **B.** `double`
- **C.** `int`
- **D.** `int *`
