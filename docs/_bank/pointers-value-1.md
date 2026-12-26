**Quick check.** What does it print?

```cpp
int x = 3, y = 8;
int *p = &x;
*p = y;
p = &y;
*p = 1;
cout << x << y;
```

- **A.** `31`
- **B.** `88`
- **C.** `81`
- **D.** `38`

??? success "Show the answer"
    **C.** `81`

    First `p` points to `x`, so `x` gets 8. Then `p` points to `y`, so `y` gets 1.

    - **A:** `*p = y` changes `x` to 8.
    - **B:** After `p = &y`, the 1 goes in `y`.
    - **D:** Both boxes change.
