**Quick check.** What does it print?

```cpp
int a[5] = {4, 9, 2, 9, 7};
int place = -1;
for (int i = 0; i < 5; i++) {
    if (a[i] == 9) {
        place = i;
        break;
    }
}
cout << place;
```

- **A.** `9`
- **B.** `1`
- **C.** `2`
- **D.** `3`

??? success "Show the answer"
    **B.** `1`

    The first 9 is in box 1. Then `break` stops the search.

    - **A:** 9 is the value. The code saves the box number.
    - **C:** It is the second box, but we count from 0.
    - **D:** Without `break` it would be 3. The search stops at the first 9.
