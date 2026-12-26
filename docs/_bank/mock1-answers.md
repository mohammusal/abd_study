??? success "Answer 1"
    **D.** `BC`

    It jumps to `case 2`. There is no `break`, so it goes on to `case 3`.

    - **A:** It starts at `case 2`, not at the top.
    - **B:** The `break` after `C` stops it.
    - **C:** There is no `break` after `B`.

??? success "Answer 2"
    **A.** `22`

    `i` is 10, 7, 4, 1. The sum is 22.

    - **B:** 4 is the number of rounds.
    - **C:** `i -= 3` jumps. It does not visit every number.
    - **D:** 1 is bigger than 0. It is added too.

??? success "Answer 3"
    **C.** Line 5

    `show` is `void`. Nothing comes back, so `x` cannot save it.

    - **A:** A `void` function is fine.
    - **B:** This line is correct.
    - **D:** This line is correct.

    Fixed code:

    ```cpp
    void show(int n) {
        cout << n;
    }
    int main() {
        show(5);
        cout << "end";
    }
    ```

??? success "Answer 4"
    **D.** `10`

    5 + 3 + 1, and the last call `f(-1)` gives 1. So 10.

    - **A:** It goes on: `f(3)` and `f(1)` add too.
    - **B:** This is with `n - 1`. Here it is `n - 2`.
    - **C:** The last call gives 1, not 0.

??? success "Answer 5"
    **C.** `1`

    `m` keeps the smallest number: 3, then 1.

    - **A:** 1 is smaller than 3, so `m` changes.
    - **B:** The sign is `<`. It looks for the smallest.
    - **D:** 2 is the place of the 1. The code prints the value.

??? success "Answer 6"
    **B.** `59`

    `*p = *q` puts 5 in `x`. Then `*q = 9` puts 9 in `y`.

    - **A:** `*p = *q` does change `x`.
    - **C:** Only the value 5 was copied. `p` still points to `x`.
    - **D:** The last step changes `y` to 9.

??? success "Answer 7"
    **A.** `56`

    `x++` gives the old 4, so `y` is 6. Then `x` is 5.

    - **B:** `x++` uses the old value. `++x` uses the new one.
    - **C:** `x` does go up to 5.
    - **D:** `x` is 5 at the end, and `y` used the old 4.

??? success "Answer 8"
    **B.** `2`

    At 3, `break` ends the loop. Only 1 and 2 were counted.

    - **A:** This is the old output, with `continue`.
    - **C:** The loop does not reach 10.
    - **D:** At 3, `break` runs before `c++`.

??? success "Answer 9"
    **A.** `544`

    `a` is `x`, so `x` is 4. `b` is a copy: it is 5 and is printed. `y` stays 4.

    - **B:** `a` has `&`. So `x` changes to 4.
    - **C:** `b` is a copy. `y` stays 4.
    - **D:** `b` is `a + 1`, so it prints 5 first.

??? success "Answer 10"
    **B.** `123321`

    Going down: 1, 2, 3. At 4 it stops. Coming back: 3, 2, 1.

    - **A:** Coming back, the last call finishes first.
    - **C:** The second print waits for the next call.
    - **D:** There is a print after the call too.

??? success "Answer 11"
    **A.** `m[i][1]`

    The row changes and the column stays 1: 2 + 4 + 6 = 12.

    - **B:** This is column 0. It prints `9`.
    - **C:** This goes from corner to corner. `m[2][2]` does not exist.
    - **D:** This is row 1. It has only 2 boxes, but `i` goes to 2.

??? success "Answer 12"
    **D.** `54`

    After `p--`, `*p` is 6. So 6 - 1 = 5. The box to the left has 4.

    - **A:** `*p - 1` takes 1 from the value 6. It does not move.
    - **B:** `p - 1` is one box to the left of the 6.
    - **C:** `p--` moves `p` from 8 to 6 first.

??? success "Answer 13"
    **A.** `Y`

    7 is not even, so the first test is false. `n > 5` is true, and `||` needs only one.

    - **B:** The second test is true, so `else` does not run.
    - **C:** `&&` needs both sides. 7 is not even.
    - **D:** Only one part of an `if`, `else if`, `else` runs.

??? success "Answer 14"
    **C.** Line 3

    The `;` is missing after `cout << i`.

    - **A:** This line is correct.
    - **B:** This line is correct. No `;` is needed here.
    - **D:** The error message may show this line. But the mistake is one line above.

    Fixed code:

    ```cpp
    int i = 1;
    while (i <= 3) {
        cout << i;
        i++;
    }
    ```

??? success "Answer 15"
    **A.** `25`

    The first `f(x)` gives 5, but nobody saves it. `x` stays 2. Then `f(2)` is 5.

    - **B:** `f(x)` gives back 2 + 3.
    - **C:** `x` is still 2 for the second call.
    - **D:** `x` in `main` is not changed. The function has a copy.

??? success "Answer 16"
    **C.** A stop, so the calls can end

    Without a stop (base case), the calls never end and the program crashes.

    - **A:** The calls repeat the work. No loop is needed.
    - **B:** Each call has its own variables.
    - **D:** One input is enough, such as `f(n)`.

??? success "Answer 17"
    **C.** Line 3

    You can use `{ }` only when you make the array. Later, fill one box at a time.

    - **A:** An array with no values is allowed.
    - **B:** This line is correct.
    - **D:** This line is correct.

    Fixed code:

    ```cpp
    int a[3];
    int b = 4;
    a[0] = 1;
    cout << b;
    ```

??? success "Answer 18"
    **C.** It gives the memory back

    The box made by `new` is gone. After that, do not use `*p`.

    - **A:** There is no box any more.
    - **B:** The program goes on with the next line.
    - **D:** `p` is still there. You can give it a new address.

??? success "Answer 19"
    **C.** `328.5`

    17 / 5 is 3, the rest is 2, and 17 / 2.0 is 8.5. There are no spaces.

    - **A:** `int` / `int` gives 3, not 3.4.
    - **B:** `/` comes first, then `%`.
    - **D:** `2.0` is a `double`, so .5 stays.

??? success "Answer 20"
    **B.** `***1**2*3`

    `j` goes from 3 down to `i`: 3 rounds, then 2, then 1. The number comes after the stars.

    - **A:** The number is printed after the inner loop.
    - **C:** The inner loop stops at `i`, not at 1.
    - **D:** When `i` is 1, `j` goes 3, 2, 1. That is 3 stars.

??? success "Answer 21"
    **B.** `char`

    The word before the name is `char`. So a `char` comes back: `'B'`.

    - **A:** This is a letter, not a test.
    - **C:** `c + 1` is an `int`. But the function gives back a `char`.
    - **D:** One letter is a `char`.

??? success "Answer 22"
    **B.** `6`

    `f(12, 18)`, `f(18, 12)`, `f(12, 6)`, `f(6, 0)`. Now `b` is 0, so it gives 6.

    - **A:** In `f(12, 6)`, `b` is 6. There is one more call.
    - **C:** When `b` is 0, it gives back `a`.
    - **D:** The first call only changes their places. It goes on.

??? success "Answer 23"
    **D.** `104`

    `a[1]` is 1, so `a[a[1]]` is `a[1]`: 1. `a[4]` is 0. `a[2]` is 4.

    - **A:** `a[2]` is the third box: 4.
    - **B:** `a[1]` is 1, not 0. So it is box 1 again.
    - **C:** You gave 3 values. `a[4]` is 0.

??? success "Answer 24"
    **B.** `int *`

    A pointer plus 1 is still a pointer. It is the address of the next box.

    - **A:** There is no letter here.
    - **C:** There is no `double` here.
    - **D:** This is the type of `*(p + 1)`.

??? success "Answer 25"
    **D.** `double`

    `7 / 2` is an `int`. Then `* 1.5` makes it a `double`.

    - **A:** `1.5` is a `double`. A `float` is written `1.5f`.
    - **B:** This is a number, not a test.
    - **C:** Only the first part is an `int`.

??? success "Answer 26"
    **B.** `421`

    `n` is 4, 3, 2, 1. The 3 is skipped. After 1 the test is false.

    - **A:** At 3, `continue` skips the print.
    - **C:** `continue` skips one round. It does not end the loop.
    - **D:** When `n` is 2 the test is true. So 1 is printed too.

??? success "Answer 27"
    **C.** `a > b`

    If `a` is bigger, give `a`. If not, give `b`.

    - **A:** The numbers are never equal here. It prints `92`.
    - **B:** This gives the smaller number. It prints `42`.
    - **D:** This is always true here. It prints `47`.

??? success "Answer 28"
    **C.** `211`

    `f(2)` prints 2, then calls `f(1)` two times. Each one prints 1.

    - **A:** The second call is `f(1)`, not `f(2)`.
    - **B:** `f(2)` runs only one time.
    - **D:** This is the old output, with one call.

??? success "Answer 29"
    **C.** `77`

    The array is the real one, so `a[0]` is 7. `n` is a copy, so it stays 7.

    - **A:** An array is not copied. `a[0]` changes.
    - **B:** It is the other way: the array changes, `n` does not.
    - **D:** `n` is a copy. The 0 is lost.

??? success "Answer 30"
    **B.** `34`

    `y` gets a copy of the value 3. Then only `y` goes up.

    - **A:** `y` goes up, not `x`.
    - **C:** `y++` does run, so `y` is 4.
    - **D:** `y` is a new box. `x` does not change.

??? success "Answer 31"
    **D.** `i > 0`

    The loop goes on while `i` is bigger than 0. The last print is 1.

    - **A:** 5 is not less than 0. Nothing is printed.
    - **B:** It stops before 1. It prints `5432`.
    - **C:** 0 is let in too. It prints `543210`.

??? success "Answer 32"
    **D.** `158`

    6 + 9 = 15. Then `f(2)` is 4 and `f(4)` is 8.

    - **A:** In `f(3)` the missing `b` is 2, not 3.
    - **B:** `f(2)` is 4, but it goes into `f` again.
    - **C:** There is a `+` between the first two. 6 + 9 = 15.

??? success "Answer 33"
    **A.** `110`

    The calls are 6, 3, 1, 0. Coming back it prints 1 % 2, 3 % 2, 6 % 2.

    - **B:** The print is after the call. So the smallest call prints first.
    - **C:** Three calls print: for 1, 3 and 6.
    - **D:** It prints `n % 2`, not `n`.

??? success "Answer 34"
    **C.** `double`

    Every box has the type before the name.

    - **A:** The array says `double`, not `float`.
    - **B:** There are no letters here.
    - **D:** 0 and 1 are `int`. But the box has a `double`.

??? success "Answer 35"
    **D.** `700`

    The first call changes `a[1]`. In the second call `p` starts at box 1, so `p[1]` is `a[2]`.

    - **A:** The function gets an address. The real boxes change.
    - **B:** Nobody changes `a[0]`.
    - **C:** The second call starts one box later. It changes `a[2]`.

??? success "Answer 36"
    **D.** `27`

    `i` is 1, 3, 9, 27. The test `27 < 20` is false, so it stops.

    - **A:** `i` jumps from 9 to 27. It is never 20.
    - **B:** 3 is only after the first round.
    - **C:** `9 < 20` is true, so there is one more round.

??? success "Answer 37"
    **A.** `123`

    A `static` box keeps its value from call to call.

    - **B:** Each call prints right away, not at the end.
    - **C:** This is the old output, without `static`.
    - **D:** `n++` runs before the print.

??? success "Answer 38"
    **D.** `1`

    3 x 2 x 1 x 1 = 6. When you multiply, the stop must give 1.

    - **A:** 3 x 2 x 1 x 3 = 18.
    - **B:** `n` is 0 there, so the answer is 0.
    - **C:** Anything times 0 is 0.

??? success "Answer 39"
    **C.** `2e`

    `v` is in box 2. The next box has `e`.

    - **A:** It prints `s[i + 1]`, the next letter.
    - **B:** Count from 0: l is 0, e is 1, v is 2.
    - **D:** `l` is in box 4. The next box is 3.

??? success "Answer 40"
    **C.** Line 3

    `p` is for an `int`. `d` is a `double`, so its address does not fit.

    - **A:** This line is correct.
    - **B:** This line is correct.
    - **D:** This line is correct. The problem is in how `p` was made.

    Fixed code:

    ```cpp
    int x = 5;
    double d = 2.5;
    int *p = &x;
    cout << x << *p;
    ```
