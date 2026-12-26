### Question 1

What does it print?

```cpp
int a[4] = {1, 3, 5, 7};
int *p = a + 1;
p++;
cout << *p << p[1];
```

- **A.** `35`
- **B.** `13`
- **C.** `57`
- **D.** `77`

??? success "Show the answer"
    **C.** `57`

    `a + 1` is box 1. `p++` moves to box 2: 5. `p[1]` is the next box: 7.

    - **A:** Do not forget `p++`.
    - **B:** `p` does not start at box 0.
    - **D:** `*p` is box 2, not box 3.

---

### Question 2

What does it print?

```cpp
int a[3] = {4, 8, 9};
int *p = a;
int x = *p++;
cout << x << *p;
```

- **A.** `48`
- **B.** `58`
- **C.** `88`
- **D.** `44`

??? success "Show the answer"
    **A.** `48`

    `*p++` gives the old box first: 4. Then `p` moves to the next box: 8.

    - **B:** `++` moves `p`. It does not add 1 to 4.
    - **C:** `x` gets the value before the move.
    - **D:** After the move, `p` is at 8.

---

### Question 3

What does it print? Look at which things change places.

```cpp
int x = 1, y = 2;
int *p = &x, *q = &y;
int *t = p;
p = q;
q = t;
cout << x << y << *p << *q;
```

- **A.** `2121`
- **B.** `1212`
- **C.** `2112`
- **D.** `1221`

??? success "Show the answer"
    **D.** `1221`

    Only the pointers change places. `x` and `y` stay 1 and 2. Now `*p` is 2 and `*q` is 1.

    - **A:** `x` and `y` do not change. There is no `*` in the swap.
    - **B:** After the swap, `p` points to `y`.
    - **C:** The boxes stay. Only the arrows move.

---

### Question 4

This code printed `6`. Then `*p + 1` was changed to `*(p + 1)`. What does it print now?

```cpp
int a[3] = {5, 8, 2};
int *p = a;
cout << *(p + 1);
```

- **A.** `6`
- **B.** `8`
- **C.** `9`
- **D.** `2`

??? success "Show the answer"
    **B.** `8`

    With `( )`, the pointer moves first. The next box has 8.

    - **A:** This is the old output: 5 + 1.
    - **C:** It opens box 1. It does not add 1 to 8.
    - **D:** `p + 1` is box 1, not box 2.

---

### Question 5

What does it print?

```cpp
int x = 5;
int *p = &x;
(*p)++;
*p *= 2;
cout << x;
```

- **A.** `12`
- **B.** `10`
- **C.** `5`
- **D.** `11`

??? success "Show the answer"
    **A.** `12`

    `(*p)++` makes `x` 6. Then `*p *= 2` makes it 12.

    - **B:** You missed the `++`.
    - **C:** `p` points to `x`, so `x` changes.
    - **D:** `++` comes first, then `x 2`.

---

### Question 6

What does it print?

```cpp
int a[5] = {0};
int *p = &a[1];
int *q = &a[4];
cout << q - p;
```

- **A.** `12`
- **B.** `4`
- **C.** `3`
- **D.** `5`

??? success "Show the answer"
    **C.** `3`

    `q - p` is the number of boxes between them: 4 - 1 = 3.

    - **A:** It counts boxes, not bytes.
    - **B:** `p` starts at box 1, not at box 0.
    - **D:** 5 is the size of the array.

---

### Question 7

Which line has the error?

```cpp linenums="1"
int x = 5;
int *p;
p = x;
cout << *p;
```

- **A.** Line 1
- **B.** Line 2
- **C.** Line 4
- **D.** Line 3

??? success "Show the answer"
    **D.** Line 3

    `p` needs an address. Write `p = &x;`.

    - **A:** This line is correct.
    - **B:** This line is correct. It makes a pointer.
    - **C:** `*p` is the right way to open the box.

    Fixed code:

    ```cpp
    int x = 5;
    int *p;
    p = &x;
    cout << *p;
    ```

---

### Question 8

Which line has the error?

```cpp linenums="1"
int x = 5;
int *p = &x;
cout << *x;
cout << x;
```

- **A.** Line 2
- **B.** Line 3
- **C.** Line 1
- **D.** Line 4

??? success "Show the answer"
    **B.** Line 3

    `x` is an `int`, not a pointer. You cannot use `*` on it.

    - **A:** This line is correct. `p` gets the address of `x`.
    - **C:** This line is correct.
    - **D:** Printing `x` is fine.

    Fixed code:

    ```cpp
    int x = 5;
    int *p = &x;
    cout << *p;
    cout << x;
    ```

---

### Question 9

`double *p;` What is the data type of `*p`?

- **A.** `double *`
- **B.** `int`
- **C.** `double`
- **D.** `char`

??? success "Show the answer"
    **C.** `double`

    `p` is a `double *`. The `*` opens the box, and the box has a `double`.

    - **A:** This is the type of `p`, not of `*p`.
    - **B:** The pointer is made for a `double`, not for an `int`.
    - **D:** There is no letter here.

---

### Question 10

It must print `9`. What goes in the empty place?

```cpp
int a[4] = {3, 6, 9, 12};
int *p = a;
cout << ____;
```

- **A.** `*(p + 2)`
- **B.** `*p + 2`
- **C.** `p[3]`
- **D.** `*(a + 1)`

??? success "Show the answer"
    **A.** `*(p + 2)`

    9 is in box 2. `*(p + 2)` is the same as `p[2]` and `a[2]`.

    - **B:** This is 3 + 2. It prints `5`.
    - **C:** Box 3 has 12.
    - **D:** Box 1 has 6.
