### Question 1

What does it print?

```cpp
void mix(int a, int &b) {
    a = a + 1;
    b = b + a;
}
int main() {
    int x = 1, y = 1;
    mix(x, y);
    mix(x, y);
    cout << x << y;
}
```

- **A.** `36`
- **B.** `13`
- **C.** `11`
- **D.** `15`

??? success "Show the answer"
    **D.** `15`

    `x` is copied, so it stays 1. In each call `a` is 2. So `y` is 3, then 5. There is no space in the print.

    - **A:** Only `b` has `&`. `x` never changes.
    - **B:** This is `y` after one call. There are two calls.
    - **C:** `y` does change, because `b` has `&`.

---

### Question 2

What does it print?

```cpp
int check(int n) {
    if (n > 5) return 1;
    n = n + 10;
    return n;
}
int main() {
    cout << check(6) << " " << check(2);
}
```

- **A.** `1 12`
- **B.** `16 12`
- **C.** `1 1`
- **D.** `1 2`

??? success "Show the answer"
    **A.** `1 12`

    `return` ends the function. For 6 it gives 1 and leaves. For 2 it goes on and gives 12.

    - **B:** After `return 1`, the next lines do not run.
    - **C:** 2 is not bigger than 5. So `return 1` is skipped.
    - **D:** `n` gets 10 more before the last `return`.

---

### Question 3

`power(3)` printed `9`. Then the call was changed to `power(3, 3)`. What does it print now?

```cpp
int power(int b, int e = 2) {
    int r = 1;
    for (int i = 0; i < e; i++) r *= b;
    return r;
}
int main() {
    cout << power(3, 3);
}
```

- **A.** `9`
- **B.** `81`
- **C.** `27`
- **D.** `6`

??? success "Show the answer"
    **C.** `27`

    `e` is now 3, not the default 2. So 3 x 3 x 3 = 27.

    - **A:** This is the old output. The default is used only when the input is missing.
    - **B:** 81 needs 4 rounds. Here there are 3.
    - **D:** The loop multiplies. It does not add.

---

### Question 4

What does it print?

```cpp
void show(int n)    { cout << "I" << n << " "; }
void show(char n)   { cout << "C" << n << " "; }
void show(double n) { cout << "D" << n << " "; }
int main() {
    show('7');
    show(7);
    show(7.0);
}
```

- **A.** `I7 I7 D7`
- **B.** `C7 I7 D7`
- **C.** `C7 I7 I7`
- **D.** `I7 I7 I7`

??? success "Show the answer"
    **B.** `C7 I7 D7`

    `'7'` is a `char`, `7` is an `int`, and `7.0` is a `double`. The type picks the function.

    - **A:** `'7'` has single quotes. It is a `char`.
    - **C:** `7.0` has a point. It is a `double`, but `cout` prints `7`.
    - **D:** The three inputs have three types.

---

### Question 5

What does it print? Look at `static`.

```cpp
int tick() {
    static int n = 0;
    n++;
    return n;
}
int main() {
    tick();
    tick();
    cout << tick();
}
```

- **A.** `1`
- **B.** `0`
- **C.** `2`
- **D.** `3`

??? success "Show the answer"
    **D.** `3`

    A `static` box is made one time and keeps its value. Three calls: 1, 2, 3.

    - **A:** This is right without `static`. Then `n` starts at 0 in every call.
    - **B:** `n++` runs before `return`.
    - **C:** The first two calls count too, even with no print.

---

### Question 6

What does it print?

```cpp
int f(int a) { return a + 1; }
int g(int a) { return a * 2; }
int main() {
    cout << f(g(3)) << " " << g(f(3));
}
```

- **A.** `7 8`
- **B.** `8 7`
- **C.** `7 7`
- **D.** `8 8`

??? success "Show the answer"
    **A.** `7 8`

    The inside call runs first. 3 x 2 = 6, then + 1 = 7. Then 3 + 1 = 4, then x 2 = 8.

    - **B:** You started from the outside. Start from the inside.
    - **C:** The order changes the answer in the second one.
    - **D:** In `f(g(3))`, `g` runs first.

---

### Question 7

Which line has the error?

```cpp linenums="1"
int add(int a, int b) {
    return a + b;
}
int main() {
    int x = add(4);
    cout << x;
}
```

- **A.** Line 1
- **B.** Line 5
- **C.** Line 2
- **D.** Line 6

??? success "Show the answer"
    **B.** Line 5

    `add` needs two inputs. There is no default value, so one input is not enough.

    - **A:** This line is correct. Each input has its own type.
    - **C:** This line is correct. It gives back an `int`.
    - **D:** Printing `x` is fine.

    Fixed code:

    ```cpp
    int add(int a, int b) {
        return a + b;
    }
    int main() {
        int x = add(4, 1);
        cout << x;
    }
    ```

---

### Question 8

Which line has the error?

```cpp linenums="1"
int box(int w = 1, int h) {
    return w * h;
}
int main() {
    cout << box(2, 3);
}
```

- **A.** Line 2
- **B.** Line 4
- **C.** Line 1
- **D.** Line 5

??? success "Show the answer"
    **C.** Line 1

    Default values must be on the right. After `w = 1`, `h` needs a default value too.

    - **A:** This line is correct.
    - **B:** `int main()` is correct.
    - **D:** The call gives both inputs. It is fine.

    Fixed code:

    ```cpp
    int box(int w, int h = 1) {
        return w * h;
    }
    int main() {
        cout << box(2, 3);
    }
    ```

---

### Question 9

The function is `double avg(int a, int b)`. What is the data type of `avg(4, 6)`?

- **A.** `int`
- **B.** `void`
- **C.** `bool`
- **D.** `double`

??? success "Show the answer"
    **D.** `double`

    Look at the word before the name. It is `double`.

    - **A:** The inputs are `int`. The question is about what comes back.
    - **B:** `void` means nothing comes back.
    - **C:** This is not a true or false answer.

---

### Question 10

It must print `8 3`. What goes in the empty place?

```cpp
void change(____) {
    a = a + b;
}
int main() {
    int x = 5, y = 3;
    change(x, y);
    cout << x << " " << y;
}
```

- **A.** `int &a, int b`
- **B.** `int a, int &b`
- **C.** `int a, int b`
- **D.** `&a, int b`

??? success "Show the answer"
    **A.** `int &a, int b`

    `x` must change, so `a` needs `&`. `y` does not change, so `b` can be a copy.

    - **B:** Now `b` has `&`, but the code changes `a`. It prints `5 3`.
    - **C:** Two copies. `x` stays 5.
    - **D:** The type is missing. It does not compile.
