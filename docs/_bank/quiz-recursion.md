### Question 1

What does it print?

```cpp
void f(int n) {
    if (n == 0) return;
    cout << n;
    f(n - 1);
    cout << n;
}
int main() {
    f(3);
}
```

- **A.** `332211`
- **B.** `321321`
- **C.** `321123`
- **D.** `321`

??? success "Show the answer"
    **C.** `321123`

    Going down it prints 3, 2, 1. Coming back it prints 1, 2, 3.

    - **A:** The second print waits for the smaller call.
    - **B:** Coming back, the smallest call finishes first.
    - **D:** There is a print after the call too.

---

### Question 2

What does it print?

```cpp
int p(int b, int e) {
    if (e == 0) return 1;
    return b * p(b, e - 1);
}
int main() {
    cout << p(2, 5);
}
```

- **A.** `10`
- **B.** `32`
- **C.** `16`
- **D.** `25`

??? success "Show the answer"
    **B.** `32`

    It multiplies by 2 five times: 2, 4, 8, 16, 32.

    - **A:** It is not 2 x 5. Each call multiplies by 2 again.
    - **C:** This is 4 times. `e` goes 5, 4, 3, 2, 1.
    - **D:** This is 5 x 5. The number that repeats is 2.

---

### Question 3

What does it print?

```cpp
int fib(int n) {
    if (n <= 1) return n;
    return fib(n - 1) + fib(n - 2);
}
int main() {
    cout << fib(6);
}
```

- **A.** `13`
- **B.** `5`
- **C.** `9`
- **D.** `8`

??? success "Show the answer"
    **D.** `8`

    Start small: 0, 1, 1, 2, 3, 5, 8. Each number is the two before it, added.

    - **A:** This is `fib(7)`, one step too far.
    - **B:** This is `fib(5)`, one step too early.
    - **C:** This is 5 + 4. Those are the inputs, not the answers.

---

### Question 4

What happens when it runs?

```cpp
int f(int n) {
    if (n == 0) return 0;
    return 1 + f(n - 2);
}
int main() {
    cout << f(5);
}
```

- **A.** It never reaches 0, and it crashes
- **B.** It prints 3
- **C.** It prints 2
- **D.** It does not compile

??? success "Show the answer"
    **A.** It never reaches 0, and it crashes

    `n` is 5, 3, 1, -1, -3... It jumps over 0. So the calls never stop.

    - **B:** This needs a stop at 1 or less, such as `n <= 0`.
    - **C:** This is for `f(4)`: 4, 2, 0. But 5 is odd.
    - **D:** The code is correct C++. The problem is in the idea.

---

### Question 5

This code printed `1234`. Then `cout` was moved above the call. What does it print now?

```cpp
void f(int n) {
    if (n == 0) return;
    cout << n;
    f(n - 1);
}
int main() {
    f(4);
}
```

- **A.** `1234`
- **B.** `4321`
- **C.** `43210`
- **D.** `4`

??? success "Show the answer"
    **B.** `4321`

    Now each call prints before the smaller call. So 4 is first.

    - **A:** This is the old output, with the print after the call.
    - **C:** At 0 it stops before the print.
    - **D:** The calls still happen: 3, 2 and 1 print too.

---

### Question 6

What does it print?

```cpp
int f(int a, int b) {
    if (a < b) return a;
    return f(a - b, b);
}
int main() {
    cout << f(17, 5);
}
```

- **A.** `3`
- **B.** `12`
- **C.** `2`
- **D.** `0`

??? success "Show the answer"
    **C.** `2`

    `a` is 17, 12, 7, 2. Now `2 < 5` is true, so it gives back 2. It is the same as `17 % 5`.

    - **A:** 3 is how many times it takes 5 away.
    - **B:** 12 is not less than 5. It goes on.
    - **D:** It stops at 2, before 0.

---

### Question 7

Which line has the error?

```cpp linenums="1"
int sum(int n) {
    if (n == 0) return;
    return n + sum(n - 1);
}
int main() {
    cout << sum(3);
}
```

- **A.** Line 1
- **B.** Line 3
- **C.** Line 6
- **D.** Line 2

??? success "Show the answer"
    **D.** Line 2

    The function is `int`. So every `return` must give back a number.

    - **A:** This line is correct.
    - **B:** This line is correct. The next call is smaller.
    - **C:** This line is correct. It prints the answer.

    Fixed code:

    ```cpp
    int sum(int n) {
        if (n == 0) return 0;
        return n + sum(n - 1);
    }
    int main() {
        cout << sum(3);
    }
    ```

---

### Question 8

It compiles, but it crashes. Which line is wrong?

```cpp linenums="1"
int fact(int n) {
    if (n <= 1) return 1;
    return n * fact(n);
}
int main() {
    cout << fact(4);
}
```

- **A.** Line 3
- **B.** Line 2
- **C.** Line 1
- **D.** Line 6

??? success "Show the answer"
    **A.** Line 3

    `fact(n)` calls with the same number. It must be smaller: `n - 1`.

    - **B:** This is a good stop. But `n` never gets there.
    - **C:** This line is correct.
    - **D:** 4 is a fine input.

    Fixed code:

    ```cpp
    int fact(int n) {
        if (n <= 1) return 1;
        return n * fact(n - 1);
    }
    int main() {
        cout << fact(4);
    }
    ```

---

### Question 9

`bool isEven(int n)` calls itself. What is the data type of `isEven(n - 2)`?

- **A.** `int`
- **B.** `char`
- **C.** `bool`
- **D.** `void`

??? success "Show the answer"
    **C.** `bool`

    Every call of the function gives back the same type: `bool`.

    - **A:** `n - 2` is an `int`. But the question is about the whole call.
    - **B:** There is no letter here.
    - **D:** Something comes back: true or false.

---

### Question 10

It must print `123`. What goes in the empty place?

```cpp
void f(int n) {
    if (n == 0) return;
    ____
}
int main() {
    f(3);
}
```

- **A.** `cout << n; f(n - 1);`
- **B.** `f(n - 1); cout << n;`
- **C.** `f(n - 1);`
- **D.** `cout << n; f(n + 1);`

??? success "Show the answer"
    **B.** `f(n - 1); cout << n;`

    The small numbers must be first. So call first, then print.

    - **A:** The print is first here. It prints `321`.
    - **C:** Nothing is printed.
    - **D:** `n` gets bigger and never reaches 0.
