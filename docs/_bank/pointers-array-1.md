**Quick check.** What does it print?

```cpp
int a[3] = {5, 6, 7};
int *p = a;
cout << *(p + 2) << *p + 2;
```

- **A.** `75`
- **B.** `77`
- **C.** `79`
- **D.** `67`

??? success "Show the answer"
    **B.** `77`

    `*(p + 2)` moves 2 boxes: 7. `*p + 2` opens the first box, then adds 2: 5 + 2 = 7.

    - **A:** The second one adds 2 to 5.
    - **C:** `*p` is still 5. `p` did not move.
    - **D:** `p + 2` is box 2, not box 1.
