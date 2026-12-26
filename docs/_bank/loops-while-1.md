**Quick check.** What does it print?

```cpp
int i = 10;
while (i > 4) {
    cout << i << " ";
    i -= 3;
}
```

- **A.** `10 7 4`
- **B.** `10 7`
- **C.** `7 4`
- **D.** `10 7 4 1`

??? success "Show the answer"
    **B.** `10 7`

    `i` is 10, then 7, then 4. The test `4 > 4` is false, so 4 is not printed.

    - **A:** 4 is not bigger than 4. The loop stops before the print.
    - **C:** The print comes before `i -= 3`, so 10 is printed first.
    - **D:** The loop stops at 4. It never gets to 1.
