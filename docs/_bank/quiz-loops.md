### Question 1

What does it print?

```cpp
int p = 1;
for (int i = 1; i <= 4; i++) {
    p *= i;
}
cout << p;
```

- **A.** `10`
- **B.** `24`
- **C.** `4`
- **D.** `6`

??? success "Show the answer"
    **B.** `24`

    `p` is 1, 2, 6, 24. The code multiplies: 1 x 2 x 3 x 4.

    - **A:** 10 is the sum. Look again: `*=` multiplies.
    - **C:** 4 is the last `i`, not `p`.
    - **D:** You stopped one round early. `i <= 4` lets 4 in.

---

### Question 2

What does it print?

```cpp
int n = 472, s = 0;
while (n > 0) {
    s += n % 10;
    n /= 10;
}
cout << s;
```

- **A.** `274`
- **B.** `472`
- **C.** `13`
- **D.** `3`

??? success "Show the answer"
    **C.** `13`

    `n % 10` takes the last digit. `n / 10` removes it. So `s` is 2 + 7 + 4 = 13.

    - **A:** The digits come in this order, but the code adds them.
    - **B:** `s` starts at 0 and only gets digits.
    - **D:** 3 is the number of digits, not their sum.

---

### Question 3

What does it print? Look at every `;`

```cpp
int s = 0, i;
for (i = 1; i <= 3; i++);
{
    s += i;
}
cout << s;
```

- **A.** `4`
- **B.** `6`
- **C.** `3`
- **D.** `0`

??? success "Show the answer"
    **A.** `4`

    The Sneaky Semicolon! The loop body is empty. After the loop `i` is 4, and `s += i` runs one time.

    - **B:** This would be right without the `;` after `for (...)`.
    - **C:** The loop stops when `i` is 4, not 3.
    - **D:** The `{ }` part still runs one time.

---

### Question 4

What does it print?

```cpp
int x = 4;
while (x-- > 1) {
    cout << x << " ";
}
cout << "end " << x;
```

- **A.** `4 3 2 end 1`
- **B.** `3 2 end 1`
- **C.** `3 2 1 end 1`
- **D.** `3 2 1 end 0`

??? success "Show the answer"
    **D.** `3 2 1 end 0`

    `x--` tests the old value, then takes 1 away. The last test is `1 > 1`: false, but `x` still becomes 0.

    - **A:** `x` goes down before the print. So 3 is first.
    - **B:** When `x` is 2, the test `2 > 1` is true. Then `x` is 1 and is printed.
    - **C:** The last test also takes 1 away. So `x` is 0.

---

### Question 5

What happens when it runs?

```cpp
int i = 1;
while (i <= 5) {
    if (i == 3) continue;
    cout << i << " ";
    i++;
}
```

- **A.** It prints 1 2 4 5
- **B.** It prints 1 2 and stops
- **C.** It prints 1 2 and never stops
- **D.** It does not compile

??? success "Show the answer"
    **C.** It prints 1 2 and never stops

    At 3, `continue` skips `i++`. So `i` stays 3 forever.

    - **A:** This is true for a `for` loop. In a `while`, `continue` can skip the `i++` line.
    - **B:** `continue` does not end the loop. `break` does.
    - **D:** The code is correct C++. The problem is in the idea.

---

### Question 6

This code printed `1 12 123`. Then the inner loop was changed to start at `i` and stop at 3. What does it print now?

```cpp
for (int i = 1; i <= 3; i++) {
    for (int j = i; j <= 3; j++) {
        cout << j;
    }
    cout << " ";
}
```

- **A.** `123 23 3`
- **B.** `123 123 123`
- **C.** `1 12 123`
- **D.** `321 32 3`

??? success "Show the answer"
    **A.** `123 23 3`

    `j` starts at `i`. So the rows are 1 to 3, 2 to 3, and 3 to 3.

    - **B:** This happens when `j` always starts at 1.
    - **C:** This is the old output.
    - **D:** `j++` counts up, not down.

---

### Question 7

Which line has the error?

```cpp linenums="1"
int sum = 0;
for (int i = 1; i <= 3; i++) {
    sum += i;
}
cout << i << " " << sum;
```

- **A.** Line 1
- **B.** Line 2
- **C.** Line 3
- **D.** Line 5

??? success "Show the answer"
    **D.** Line 5

    `i` is made inside the `for` line. After the loop, `i` does not exist.

    - **A:** This line is correct. It makes `sum` and gives it 0.
    - **B:** This line is correct. It has two `;` and no `;` at the end.
    - **C:** Inside the loop, `i` exists. This is fine.

    Fixed code:

    ```cpp
    int sum = 0;
    for (int i = 1; i <= 3; i++) {
        sum += i;
    }
    cout << sum;
    ```

---

### Question 8

Which line has the error?

```cpp linenums="1"
int x = 0;
do {
    x++;
} while (x < 3)
cout << x;
```

- **A.** Line 2
- **B.** Line 4
- **C.** Line 3
- **D.** Line 5

??? success "Show the answer"
    **B.** Line 4

    A `do-while` needs a `;` after the test.

    - **A:** `do {` is correct. The test comes at the end.
    - **C:** `x++;` is correct.
    - **D:** This line is correct. The problem is just before it.

    Fixed code:

    ```cpp
    int x = 0;
    do {
        x++;
    } while (x < 3);
    cout << x;
    ```

---

### Question 9

`sum` is an `int`. What is the data type of `sum / 2.0`?

- **A.** `int`
- **B.** `bool`
- **C.** `double`
- **D.** `float`

??? success "Show the answer"
    **C.** `double`

    `2.0` is a `double`. When an `int` meets a `double`, the result is a `double`.

    - **A:** This is true for `sum / 2`. But here it is `2.0`.
    - **B:** This is not a test. It is a number.
    - **D:** A number like `2.0` is a `double`. A `float` is written `2.0f`.

---

### Question 10

Which loop prints the same as this one?

```cpp
for (int i = 0; i < 3; i++) {
    cout << i;
}
```

- **A.** 

    ```cpp
    int i = 0;
    while (i < 3) {
        cout << i;
        i++;
    }
    ```

- **B.** 

    ```cpp
    int i = 0;
    while (i < 3) {
        i++;
        cout << i;
    }
    ```

- **C.** 

    ```cpp
    int i = 1;
    while (i <= 3) {
        cout << i;
        i++;
    }
    ```

- **D.** 

    ```cpp
    int i = 0;
    while (i <= 3) {
        cout << i;
        i++;
    }
    ```


??? success "Show the answer"
    **A.**

    Same start, same test, and the change comes after the print. Both print `012`.

    - **B:** Here `i++` comes before the print. It prints `123`.
    - **C:** It starts at 1. It prints `123`.
    - **D:** `<=` gives one more round. It prints `0123`.
