**Quick check.** What does it print?

```cpp
int *p = new int[3]{4, 5, 6};
p[1] = p[0] + p[2];
cout << p[1];
delete[] p;
```

- **A.** `10`
- **B.** `5`
- **C.** `9`
- **D.** `11`

??? success "Show the answer"
    **A.** `10`

    `p[1]` gets `p[0] + p[2]`: 4 + 6 = 10. You use `p` like an array.

    - **B:** 5 is the old value of `p[1]`.
    - **C:** 9 is 4 + 5. Box 2 has 6.
    - **D:** 11 is 5 + 6. Box 0 has 4.
