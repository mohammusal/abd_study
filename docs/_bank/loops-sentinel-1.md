**Quick check.** What does it print?

```cpp
int x, sum = 0;
cin >> x;
while (x != -1) {
    sum += x;
    cin >> x;
}
cout << sum;
```

The user types: `4 6 -1 9`

- **A.** `9`
- **B.** `10`
- **C.** `18`
- **D.** `19`

??? success "Show the answer"
    **B.** `10`

    4 + 6 = 10. Then `x` is -1, so the loop stops. Nobody reads the 9.

    - **A:** The -1 only stops the loop. It is not added.
    - **C:** The loop stops at -1, so the 9 is never read. The -1 is not added.
    - **D:** The loop stops at -1, so the 9 is never read.
