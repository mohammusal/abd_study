### Question 1

What does it print?

```cpp
int a[5] = {4, 9, 2, 9, 1};
int k = 0;
for (int i = 1; i < 5; i++) {
    if (a[i] > a[k]) k = i;
}
cout << k;
```

- **A.** `9`
- **B.** `1`
- **C.** `3`
- **D.** `0`

??? success "Show the answer"
    **B.** `1`

    `k` is the place of the biggest number, not the number. 9 is first seen in box 1. The second 9 is not bigger.

    - **A:** 9 is `a[k]`. The code prints `k`.
    - **C:** `9 > 9` is false, so `k` does not move to 3.
    - **D:** `a[1]` is bigger than `a[0]`, so `k` changes.

---

### Question 2

What does it print?

```cpp
int a[4] = {1, 2, 3, 4};
for (int i = 0; i < 3; i++) {
    a[i + 1] = a[i];
}
cout << a[0] << a[1] << a[2] << a[3];
```

- **A.** `1123`
- **B.** `2344`
- **C.** `1234`
- **D.** `1111`

??? success "Show the answer"
    **D.** `1111`

    `a[1]` gets 1. Then `a[2]` gets the new `a[1]`: 1 again. The 1 goes to every box.

    - **A:** This happens if the loop starts from the end.
    - **B:** The value moves to the right, not to the left.
    - **C:** The boxes do change.

---

### Question 3

With a loop from the start, this code printed `1111`. Now the loop goes from the end. What does it print?

```cpp
int a[4] = {1, 2, 3, 4};
for (int i = 3; i > 0; i--) {
    a[i] = a[i - 1];
}
cout << a[0] << a[1] << a[2] << a[3];
```

- **A.** `1123`
- **B.** `1111`
- **C.** `4321`
- **D.** `1234`

??? success "Show the answer"
    **A.** `1123`

    `a[3]` gets 3, `a[2]` gets 2, and `a[1]` gets 1. No value is lost too early.

    - **B:** This is the old output.
    - **C:** The values move one box. They do not turn around.
    - **D:** Three boxes change.

---

### Question 4

What does it print?

```cpp
char s[] = "banana";
int n = 0;
for (int i = 0; s[i] != '\0'; i++) {
    if (s[i] == 'a') n++;
}
cout << n;
```

- **A.** `6`
- **B.** `1`
- **C.** `3`
- **D.** `0`

??? success "Show the answer"
    **C.** `3`

    The loop goes over each letter until `\0`. It counts the letter `a`: 3 times.

    - **A:** 6 is the number of letters.
    - **B:** It does not stop at the first `a`.
    - **D:** `n` starts at 0 and goes up for each `a`.

---

### Question 5

What does it print?

```cpp
int m[3][3] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
int s = 0;
for (int i = 0; i < 3; i++) {
    s += m[i][i];
}
cout << s;
```

- **A.** `45`
- **B.** `15`
- **C.** `6`
- **D.** `12`

??? success "Show the answer"
    **B.** `15`

    `m[i][i]` has the same row and column: 1, 5, 9. The sum is 15.

    - **A:** 45 is the sum of all boxes.
    - **C:** 6 is the sum of row 0.
    - **D:** 12 is the sum of column 0.

---

### Question 6

What does it print?

```cpp
int a[4] = {2, 0, 3, 1};
cout << a[a[0]] << a[a[3]];
```

- **A.** `21`
- **B.** `03`
- **C.** `31`
- **D.** `30`

??? success "Show the answer"
    **D.** `30`

    Inside first. `a[0]` is 2, and `a[2]` is 3. Then `a[3]` is 1, and `a[1]` is 0.

    - **A:** These are `a[0]` and `a[3]`. Go one step more.
    - **B:** The order is wrong. `a[a[0]]` is printed first.
    - **C:** `a[a[3]]` is `a[1]`, and that is 0.

---

### Question 7

Which line has the error?

```cpp linenums="1"
int a[3] = {1, 2, 3, 4};
int s = 0;
for (int i = 0; i < 3; i++) s += a[i];
cout << s;
```

- **A.** Line 1
- **B.** Line 2
- **C.** Line 3
- **D.** Line 4

??? success "Show the answer"
    **A.** Line 1

    4 values do not fit in 3 boxes.

    - **B:** This line is correct.
    - **C:** The boxes are 0, 1 and 2. The loop is correct.
    - **D:** This line is correct.

    Fixed code:

    ```cpp
    int a[4] = {1, 2, 3, 4};
    int s = 0;
    for (int i = 0; i < 3; i++) s += a[i];
    cout << s;
    ```

---

### Question 8

It compiles, but it goes outside the array. Which line is wrong?

```cpp linenums="1"
int a[4] = {1, 2, 3, 4};
int s = 0;
for (int i = 0; i <= 4; i++)
    s += a[i];
cout << s;
```

- **A.** Line 1
- **B.** Line 4
- **C.** Line 3
- **D.** Line 5

??? success "Show the answer"
    **C.** Line 3

    `i <= 4` lets 4 in. But the last box is `a[3]`.

    - **A:** 4 values in 4 boxes. This is fine.
    - **B:** This line is fine if `i` is right. The loop line gives a wrong `i`.
    - **D:** This line only prints.

    Fixed code:

    ```cpp
    int a[4] = {1, 2, 3, 4};
    int s = 0;
    for (int i = 0; i < 4; i++)
        s += a[i];
    cout << s;
    ```

---

### Question 9

`char s[] = "exam";` What is the data type of `s[0] + 1`?

- **A.** `char`
- **B.** `int`
- **C.** `string`
- **D.** `double`

??? success "Show the answer"
    **B.** `int`

    A `char` plus an `int` gives an `int`. The letter becomes its number.

    - **A:** `s[0]` alone is a `char`. But `+ 1` changes the type.
    - **C:** `+ 1` does not add text here.
    - **D:** There is no number with a point.

---

### Question 10

It must print `246`. What goes in the empty place?

```cpp
int a[3];
for (int i = 0; i < 3; i++) {
    a[i] = ____;
    cout << a[i];
}
```

- **A.** `i * 2`
- **B.** `i + 2`
- **C.** `2 * i + 1`
- **D.** `(i + 1) * 2`

??? success "Show the answer"
    **D.** `(i + 1) * 2`

    `i` is 0, 1, 2. So `i + 1` is 1, 2, 3. Times 2 is 2, 4, 6.

    - **A:** `i` starts at 0. It prints `024`.
    - **B:** It prints `234`.
    - **C:** It prints `135`.
