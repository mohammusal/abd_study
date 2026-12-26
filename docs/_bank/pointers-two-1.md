**Quick check.** What does it print?

```cpp
int x = 1;
int *p = &x;
int *q = p;
(*q)++;
(*p)++;
cout << x;
```

- **A.** `1`
- **B.** `2`
- **C.** `3`
- **D.** `4`

??? success "Show the answer"
    **C.** `3`

    `p` and `q` point to the same box, `x`. It goes up two times.

    - **A:** `(*q)++` changes the box, not a copy.
    - **B:** Both lines change `x`.
    - **D:** There are two steps, not three.
