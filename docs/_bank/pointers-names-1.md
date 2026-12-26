**Quick check.** What is the data type of `q`?

```cpp
int *p, q;
```

- **A.** `int*`
- **B.** `char`
- **C.** `double`
- **D.** `int`

??? success "Show the answer"
    **D.** `int`

    The `*` belongs to `p` only. For two pointers, write `int *p, *q;`.

    - **A:** Only `p` has a `*`. Each pointer needs its own `*`.
    - **B:** The line starts with `int`, not `char`.
    - **C:** The line starts with `int`, not `double`.
