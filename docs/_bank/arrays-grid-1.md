**Quick check.** What does it print?

```cpp
int m[2][2] = {{1, 2}, {3, 4}};
cout << m[0][1] << m[1][0];
```

- **A.** `23`
- **B.** `32`
- **C.** `14`
- **D.** `12`

??? success "Show the answer"
    **A.** `23`

    `m[0][1]` is row 0, column 1: 2. `m[1][0]` is row 1, column 0: 3.

    - **B:** The row number comes first.
    - **C:** These are `m[0][0]` and `m[1][1]`.
    - **D:** The second number is in row 1.
