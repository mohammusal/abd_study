**Quick check.** This code printed `1 3 5`. Then `i < 6` was changed to `i < 5`. What does it print now?

```cpp
for (int i = 1; i < 5; i += 2) {
    cout << i << " ";
}
```

- **A.** `1 3`
- **B.** `1 3 5`
- **C.** `1 2 3 4`
- **D.** `3 5`

??? success "Show the answer"
    **A.** `1 3`

    `i` is 1, 3, 5. Now `5 < 5` is false, so 5 is not printed.

    - **B:** This is the old output. 5 is not less than 5.
    - **C:** `i += 2` adds 2 each time, not 1.
    - **D:** `i` starts at 1, so 1 is printed first.
