**Quick check.** What does it print? Remember: true is 1 and false is 0.

```cpp
int a = 5, b = 5;
int *p = &a, *q = &b;
cout << (p == q) << " " << (*p == *q);
```

- **A.** `1 1`
- **B.** `0 1`
- **C.** `1 0`
- **D.** `0 0`

??? success "Show the answer"
    **B.** `0 1`

    `p` and `q` point to two different boxes, so 0. Both boxes have 5 inside, so 1.

    - **A:** The values are equal, but `a` and `b` are two boxes.
    - **C:** This is the other way: `p == q` asks about the box.
    - **D:** `*p` is 5 and `*q` is 5, so the second test is true.
