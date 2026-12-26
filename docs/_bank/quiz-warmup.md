### Question 1

What does it print?

```cpp
cout << 7 / 2 + 7 % 2;
```

- **A.** `4`
- **B.** `4.5`
- **C.** `3`
- **D.** `5`

??? success "Show the answer"
    **A.** `4`

    `7 / 2` is 3, and `7 % 2` is 1. 3 + 1 = 4. [Read note 1](#note-1)

    - **B:** Two `int` numbers give an `int`. There is no `.5`.
    - **C:** You forgot to add the rest, which is 1.
    - **D:** `7 / 2` is cut to 3, not rounded to 4.

---

### Question 2

What is the data type of `5 / 2.0`?

- **A.** `int`
- **B.** `float`
- **C.** `double`
- **D.** `bool`

??? success "Show the answer"
    **C.** `double`

    One side is a `double`, so the result is a `double`. [Read note 2](#note-2)

    - **A:** This is true for `5 / 2`. Look at the `.0`.
    - **B:** `2.0` is a `double`. `2.0f` is a `float`.
    - **D:** This is a number, not a test.

---

### Question 3

What does it print?

```cpp
double price = 3.9;
int x = price;
cout << x;
```

- **A.** `3.9`
- **B.** `4`
- **C.** It does not compile
- **D.** `3`

??? success "Show the answer"
    **D.** `3`

    An `int` cannot keep `.9`. C++ cuts it off. [Read note 3](#note-3)

    - **A:** `x` is an `int`. It has no decimal part.
    - **B:** C++ does not round here. It cuts.
    - **C:** This is allowed. C++ changes the value for you.

---

### Question 4

What is the data type of `'A' + 1`?

- **A.** `char`
- **B.** `int`
- **C.** `string`
- **D.** `double`

??? success "Show the answer"
    **B.** `int`

    A `char` is a small number inside. In math it becomes an `int`: 65 + 1 = 66. [Read note 4](#note-4)

    - **A:** It is a `char` again only if you save it in a `char`.
    - **C:** `'A'` with single quotes is one `char`, not a string.
    - **D:** There is no decimal point here.

---

### Question 5

What does it print?

```cpp
int a = 5;
int b = a++ + 2;
cout << a << " " << b;
```

- **A.** `6 8`
- **B.** `5 7`
- **C.** `6 7`
- **D.** `5 8`

??? success "Show the answer"
    **C.** `6 7`

    `a++` gives the old value 5 first. Then `a` becomes 6. So `b` is 5 + 2. [Read note 5](#note-5)

    - **A:** This is true for `++a`. Here `++` comes after.
    - **B:** `a++` still changes `a` to 6.
    - **D:** Both parts are wrong. `a` changes, and `b` uses the old `a`.

---

### Question 6

What does it print?

```cpp
cout << 2 + 3 * 4 % 5;
```

- **A.** `4`
- **B.** `0`
- **C.** `14`
- **D.** `10`

??? success "Show the answer"
    **A.** `4`

    `*` and `%` go first, from left to right: 12, then 2. Then 2 + 2 = 4. [Read note 6](#note-6)

    - **B:** Do not add first. `+` waits.
    - **C:** You forgot `% 5`.
    - **D:** Go from left to right: `3 * 4` comes before `4 % 5`.

---

### Question 7

What does it print?

```cpp
cout << fixed << setprecision(2) << 3.14159;
```

- **A.** `3.1`
- **B.** `3.14`
- **C.** `3.14159`
- **D.** `3.142`

??? success "Show the answer"
    **B.** `3.14`

    With `fixed`, the 2 means two digits after the point. [Read note 7](#note-7)

    - **A:** This happens without `fixed`. Then 2 means two digits in total.
    - **C:** `setprecision` changes how many digits you see.
    - **D:** This has three digits after the point.

---

### Question 8

What does it print?

```cpp
int age;
char letter;
cin >> age >> letter;
cout << letter << " " << age;
```

The user types: `25x`

- **A.** `25 x`
- **B.** `2 5`
- **C.** `5 2`
- **D.** `x 25`

??? success "Show the answer"
    **D.** `x 25`

    `cin` reads digits into `age` and stops at `x`. Then `x` goes into `letter`. [Read note 8](#note-8)

    - **A:** Look at the `cout` line. `letter` is printed first.
    - **B:** An `int` takes all the digits together: 25.
    - **C:** An `int` takes all the digits together: 25.

---

### Question 9

What does it print? Look at the `=`

```cpp
int x = 0;
if (x = 5)
    cout << "yes";
else
    cout << "no";
```

- **A.** `no`
- **B.** `yes`
- **C.** It does not compile
- **D.** `5`

??? success "Show the answer"
    **B.** `yes`

    One `=` saves 5 in `x`. The test is then 5, and any number except 0 is true. [Read note 9](#note-9)

    - **A:** This is true for `x == 5`, with two `=`.
    - **C:** It compiles, and it is a famous trap.
    - **D:** Nothing prints `x`.

---

### Question 10

What does it print?

```cpp
int x = 10;
cout << (1 < x) << (x < 5);
```

- **A.** `10`
- **B.** `truefalse`
- **C.** `11`
- **D.** `01`

??? success "Show the answer"
    **A.** `10`

    `1 < 10` is true and prints 1. `10 < 5` is false and prints 0. [Read note 10](#note-10)

    - **B:** `cout` prints a test as 1 or 0, not as a word.
    - **C:** 10 is not less than 5, so the second test is 0.
    - **D:** The order is wrong. The first test is the true one.

---

### Question 11

What does it print?

```cpp
int a = 3;
if (a > 0)
    if (a > 5)
        cout << "A";
else
    cout << "B";
```

- **A.** `A`
- **B.** Nothing
- **C.** `B`
- **D.** `AB`

??? success "Show the answer"
    **C.** `B`

    `else` belongs to the nearest `if`, which is `a > 5`. That is false, so it prints B. [Read note 11](#note-11)

    - **A:** 3 is not bigger than 5.
    - **B:** The spaces trick you. `else` belongs to the second `if`.
    - **D:** `if` and `else` never both run.

---

### Question 12

What does it print?

```cpp
int day = 2;
switch (day) {
    case 1: cout << "one ";
    case 2: cout << "two ";
    case 3: cout << "three "; break;
    default: cout << "other ";
}
```

- **A.** `two`
- **B.** `two three`
- **C.** `one two three`
- **D.** `two three other`

??? success "Show the answer"
    **B.** `two three`

    It starts at `case 2`. There is no `break`, so it falls into `case 3`. [Read note 12](#note-12)

    - **A:** There is no `break` after `case 2`.
    - **C:** It jumps to `case 2`. It does not start at `case 1`.
    - **D:** The `break` in `case 3` stops it.

---

### Question 13

Which line has the error?

```cpp linenums="1"
const int MAX = 10;
MAX = 20;
int x = MAX + 1;
cout << x;
```

- **A.** Line 1
- **B.** Line 3
- **C.** Line 4
- **D.** Line 2

??? success "Show the answer"
    **D.** Line 2

    `const` means the value can never change. Line 2 tries to change it. [Read note 13](#note-13)

    - **A:** This is correct. A `const` gets its value here.
    - **B:** Reading `MAX` is fine. Only changing it is wrong.
    - **C:** This line is correct.

    Fixed code:

    ```cpp
    const int MAX = 10;

    int x = MAX + 1;
    cout << x;
    ```

---

### Question 14

What does it print? Look at every `;`

```cpp
int x = 2;
if (x > 5);
    cout << "big";
```

- **A.** `big`
- **B.** Nothing
- **C.** It does not compile
- **D.** `2`

??? success "Show the answer"
    **A.** `big`

    The `;` ends the `if`. So the `cout` line always runs. [Read note 14](#note-14)

    - **B:** The `cout` line does not belong to the `if`.
    - **C:** It compiles. You may see only a warning.
    - **D:** Nothing prints `x`.

---

### Question 15

What does it print?

```cpp
int x = 7;
if (x > 3 && x % 2 == 0)
    cout << "A";
else if (x > 5 || x == 0)
    cout << "B";
else
    cout << "C";
```

- **A.** `A`
- **B.** `C`
- **C.** `B`
- **D.** `AB`

??? success "Show the answer"
    **C.** `B`

    `&&` needs both sides true, but 7 is odd. `||` needs only one true side, and `7 > 5` is true. [Read note 15](#note-15)

    - **A:** `7 % 2` is 1, so the second side is false.
    - **B:** The second test is true, so `else` does not run.
    - **D:** In an `if / else if` list, only one part runs.
