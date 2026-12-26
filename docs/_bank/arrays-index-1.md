**Quick check.** What does it print?

```cpp
int a[4] = {2, 4, 6, 8};
int i = 1;
a[i] = a[i + 1];
a[i + 1] = 0;
cout << a[0] << a[1] << a[2] << a[3];
```

- **A.** `2468`
- **B.** `2608`
- **C.** `2668`
- **D.** `4608`

??? success "Show the answer"
    **B.** `2608`

    `a[1]` gets the value of `a[2]`: 6. Then `a[2]` gets 0.

    - **A:** Two boxes change.
    - **C:** The last line puts 0 in `a[2]`.
    - **D:** The first box is `a[0]`. It does not change.
