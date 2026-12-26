??? success "Answer 1"
    **A.** `32`

    `a` is 5, then `b` is 2, then `a` is 3. The values changed places.

    - **B:** `b` is `a - b`: 5 - 3 = 2.
    - **C:** Trace it: both values change.
    - **D:** The last line takes 2 from `a`.

??? success "Answer 2"
    **D.** `9 6 3`

    `i`, `j` are 1, 10, then 2, 8, then 3, 6. At 4, 4 it stops.

    - **A:** Both change: `i` goes up 1, `j` goes down 2.
    - **B:** `4 < 4` is false. So 0 is not printed.
    - **C:** It prints `j - i`, not `j`.

??? success "Answer 3"
    **D.** `4105`

    `f` uses the `x` at the top: 4, then 5. `main` has its own `x`: 10.

    - **A:** The `x` at the top keeps its value. The second call gives 5.
    - **B:** `f` cannot see the `x` inside `main`.
    - **C:** `x++` runs before `return`.

??? success "Answer 4"
    **D.** `24`

    It adds 6 four times. It is the same as 6 x 4.

    - **A:** The calls add. They do not multiply.
    - **B:** It adds `a` again and again. It is not 6 + 4.
    - **C:** This is 3 times. `b` goes 4, 3, 2, 1.

??? success "Answer 5"
    **B.** `a[9]`

    10 boxes have the numbers 0 to 9.

    - **A:** This box does not exist.
    - **C:** This is the first box.
    - **D:** This is far outside the array.

??? success "Answer 6"
    **D.** `9`

    `p` moves 2 boxes each time: 1 + 3 + 5 = 9.

    - **A:** Box 4 is still inside the array. 5 is added too.
    - **B:** It starts at box 0, not at box 1.
    - **C:** `p += 2` jumps over 2 and 4.

??? success "Answer 7"
    **A.** `bool`

    `<` is a test. A test is true or false.

    - **B:** It prints 1, but its type is `bool`.
    - **C:** There is no text here.
    - **D:** Each side is a `char`. The whole test is not.

??? success "Answer 8"
    **C.** `03`

    `i` is 0, then 3. At 6 the test is false.

    - **A:** 6 is not less than 6.
    - **B:** `i` starts at 0 and goes up by 3.
    - **D:** This is the old output, with `i += 2`.

??? success "Answer 9"
    **D.** `93`

    `a` is 12, `b` is 3, `a` is 9. Both have `&`, so `x` and `y` change places.

    - **A:** The last line changes `a` from 12 to 9.
    - **B:** `b` is 12 - 9 = 3.
    - **C:** Both inputs have `&`. `main` sees the change.

??? success "Answer 10"
    **D.** `n + f(n - 1)`

    4 + 3 + 2 + 1 + 0 = 10.

    - **A:** The stop gives 0. Anything times 0 is 0.
    - **B:** This jumps: 4 + 2 = 6.
    - **C:** This counts the calls. It prints `4`.

??? success "Answer 11"
    **B.** Line 2

    "cat" needs 4 boxes: 3 letters and the end mark `\0`.

    - **A:** This line is correct.
    - **C:** Printing a `char` array is fine.
    - **D:** This line is correct.

    Fixed code:

    ```cpp
    int n = 3;
    char s[4] = "cat";
    cout << s;
    cout << n;
    ```

??? success "Answer 12"
    **C.** Line 3

    `delete` needs the pointer, not the value. Write `delete p;`.

    - **A:** This line is correct. The box starts with 4.
    - **B:** This line is correct. It prints 4.
    - **D:** This line is correct.

    Fixed code:

    ```cpp
    int *p = new int(4);
    cout << *p;
    delete p;
    cout << "end";
    ```

??? success "Answer 13"
    **A.** `8`

    `k` gets 7, and .9 is cut. `'B' - 'A'` is 1. So 8.

    - **B:** `k` is an `int`. It has no point.
    - **C:** `'B'` is one more than `'A'`, so 1 is added.
    - **D:** C++ cuts. It does not round 7.9 to 8.

??? success "Answer 14"
    **A.** `5`

    `x` is 10: even, so it is skipped. Then `x` is 5: it is printed. `5 > 5` is false.

    - **B:** The loop stops when `x` is 5.
    - **C:** 10 is even. `continue` skips the print.
    - **D:** Even numbers are skipped, not printed.

??? success "Answer 15"
    **B.** `4`

    Inside first: 5 gives 16, 16 gives 8, 8 gives 4.

    - **A:** This is only the first call.
    - **C:** There are three calls. This is after two.
    - **D:** This is after four calls.

??? success "Answer 16"
    **C.** `DCBA`

    The print waits for the next letter. So `D` is printed first.

    - **A:** This is with the print before the call.
    - **B:** The other calls print too, when they finish.
    - **D:** `E` is bigger than `D`, so it stops before the print.

??? success "Answer 17"
    **D.** `32`

    Each box is 2 times the box before: 1, 2, 4, 8, 16, 32.

    - **A:** It is not 5 x 2. It doubles every time.
    - **B:** This is `a[4]`.
    - **C:** There is no box 6. The last one is `a[5]`.

??? success "Answer 18"
    **B.** `22`

    `x` is 8. `*p` is the same box, so 8 / 4 = 2 goes in `x`.

    - **A:** `x` changes two times.
    - **C:** `x` and `*p` are one box. They are always equal.
    - **D:** `x` is already 8 when `*p` is read.

??? success "Answer 19"
    **D.** `7`

    4 * 2 is 8 and 9 / 2 is 4. So 3 + 8 - 4 = 7.

    - **A:** `/` goes before `-`.
    - **B:** `9 / 2` is 4, because both are `int`.
    - **C:** `*` goes before `+`. Do not add 3 + 4 first.

??? success "Answer 20"
    **B.** Line 2

    The three parts of `for` need `;` between them, not `,`.

    - **A:** This line is correct.
    - **C:** This line is correct.
    - **D:** This line is correct.

    Fixed code:

    ```cpp
    int s = 0;
    for (int i = 0; i < 4; i++) {
        s += i;
    }
    cout << s;
    ```

??? success "Answer 21"
    **A.** Line 1

    Every input needs its own type: `int w, int h`.

    - **B:** This line is correct.
    - **C:** This line is correct.
    - **D:** The call has two inputs. This is fine.

    Fixed code:

    ```cpp
    int area(int w, int h) {
        return w * h;
    }
    int main() {
        cout << area(2, 3);
    }
    ```

??? success "Answer 22"
    **D.** `3124`

    Odd numbers print going down: 3, 1. Even numbers print coming back: 2, 4.

    - **A:** Even numbers wait for the smaller call.
    - **B:** Going down, 3 comes before 1.
    - **C:** Coming back, 2 finishes before 4.

??? success "Answer 23"
    **C.** `2 - i`

    `i` is 0, 1, 2. So the boxes are 2, 1, 0.

    - **A:** The first one is `a[-2]`. That box does not exist.
    - **B:** It goes from the start. It prints `789`.
    - **D:** The first one is `a[3]`. That box does not exist.

??? success "Answer 24"
    **C.** `55`

    `++*p` adds 1 to box 0: 5. `++p` moves to box 1, and it has 5.

    - **A:** `++p` moves one box, not two. And box 0 is 5 now.
    - **B:** Box 1 is still 5. Only box 0 changed.
    - **D:** `++*p` changes the value to 5.

??? success "Answer 25"
    **C.** `101`

    True prints 1 and false prints 0. `a < 4` is false, and `!` turns it into true.

    - **A:** 4 is not equal to 5.
    - **B:** `cout` prints 1 and 0 for tests.
    - **D:** `!` turns false into true.

??? success "Answer 26"
    **C.** `4321`

    `r` is 4, 43, 432, 4321. It builds the number from the last digit.

    - **A:** `r * 10` moves the digits. They are not only added.
    - **B:** The last round is for `n` = 1.
    - **D:** The last digit is taken first. So the number turns around.

??? success "Answer 27"
    **C.** Nothing

    `void` means no value comes back. So you cannot save it in a variable.

    - **A:** It can print text. But printing is not giving back.
    - **B:** The type is fixed: no value.
    - **D:** 0 is a value. `void` gives no value.

??? success "Answer 28"
    **B.** `15`

    Start from the stop: 1, then 3, then 7, then 15.

    - **A:** Do not forget the `+ 1` in each step.
    - **C:** This is `f(3)`.
    - **D:** This is `f(5)`.

??? success "Answer 29"
    **B.** `2`

    For each 0 it adds the row number: 0 in row 0, then 1 + 1 in row 1.

    - **A:** 3 is how many zeros there are. The code adds `r`.
    - **C:** 6 is the sum of all values.
    - **D:** Row 1 has two zeros, and each adds 1.

??? success "Answer 30"
    **A.** `*p`

    `*p` opens the box at the address in `p`. That box is `x`.

    - **B:** `p` is the address of `x`, not the box.
    - **C:** This is the address of `x`.
    - **D:** This is the address of `p` itself.

??? success "Answer 31"
    **A.** `i++; cout << i;`

    First go up, then print: 1, 2, 3, 4.

    - **B:** `i++` gives the old value. The output is `0123`.
    - **C:** It adds 1 two times. The output is `2345`.
    - **D:** It prints first. The output is `0123`.

??? success "Answer 32"
    **B.** `n % 10`

    The rest after dividing by 10 is the last digit: 8 and 0.

    - **A:** This gives the last two digits. It prints `5840`.
    - **C:** This only takes 10 away. It prints `34830`.
    - **D:** This removes the last digit. It prints `354`.

??? success "Answer 33"
    **B.** `4`

    It counts the digits: 5072, 507, 50, 5. That is 4 calls, and each gives 1.

    - **A:** The last call gives 1 too.
    - **C:** This is the sum of the digits. The code adds 1 each time.
    - **D:** `n` is 5072, 507, 50, 5. Only 4 calls.

??? success "Answer 34"
    **A.** `3`

    It counts the boxes that are equal to `a[0]`: boxes 0, 2 and 4.

    - **B:** Only the boxes with a 3 count.
    - **C:** It adds 1 for each one, not 3.
    - **D:** `i` starts at 0. So box 0 counts too.

??? success "Answer 35"
    **D.** `222`

    `x` gets 2, and it is printed. Then `main` prints `x` = 2 and `y` = 2.

    - **A:** `f` has the address of `x`. So `x` really changes.
    - **B:** `*a` got 2 before `b` became 100.
    - **C:** `b` is a copy. `y` stays 2.

??? success "Answer 36"
    **C.** `3`

    The inner loop runs 0 times, then 1, then 2. 0 + 1 + 2 = 3.

    - **A:** 2 is only the last round of the outer loop.
    - **B:** This is with `j <= i`.
    - **D:** The inner loop stops at `i`, not at 3.

??? success "Answer 37"
    **C.** `5412`

    The number of inputs picks the function: 2 + 3, then 4, then 2 x 2 x 3.

    - **A:** With three inputs, the function multiplies.
    - **B:** With two inputs, the function adds.
    - **D:** The numbers are printed side by side. They are not added.

??? success "Answer 38"
    **B.** `f(4)`

    `f(5)` waits until `f(4)` is done.

    - **A:** With a stop, every call finishes.
    - **C:** It starts first, but it waits.
    - **D:** Only one call works. The other one waits.

??? success "Answer 39"
    **A.** `54321`

    Box 0 and box 4 change places. Then box 1 and box 3 do.

    - **B:** This is after one round. There are two.
    - **C:** The boxes do change places.
    - **D:** `t` keeps the old value and puts it on the right side.

??? success "Answer 40"
    **B.** `double`

    `*p` is an `int`. With `0.5` the result is a `double`.

    - **A:** `0.5` is a `double`.
    - **C:** `*p` alone is an `int`. But `0.5` changes it.
    - **D:** `p` is an `int *`. `*p` is the value.
