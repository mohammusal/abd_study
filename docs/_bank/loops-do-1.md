**Quick check.** What does it print?

```cpp
int x = 10;
do {
    cout << x << " ";
    x += 5;
} while (x < 10);
cout << "end " << x;
```

- **A.** `end 10`
- **B.** `10 15 end 20`
- **C.** `10 end 15`
- **D.** `10 end 10`

??? success "Show the answer"
    **C.** `10 end 15`

    The body runs one time before the test. Then `15 < 10` is false.

    - **A:** This is what a `while` loop does. A `do-while` runs at least one time.
    - **B:** After the first round the test is false. There is no second round.
    - **D:** `x += 5` already ran, so `x` is 15.
