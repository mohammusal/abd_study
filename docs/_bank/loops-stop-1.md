**Quick check.** What does it print?

```cpp
for (int i = 1; i <= 6; i++) {
    if (i % 2 == 0) continue;
    if (i == 5) break;
    cout << i;
}
```

- **A.** `135`
- **B.** `13`
- **C.** `246`
- **D.** `1356`

??? success "Show the answer"
    **B.** `13`

    2 and 4 are skipped. At 5 the loop ends before the print.

    - **A:** At 5, `break` runs before `cout`. So 5 is not printed.
    - **C:** Even numbers are the ones that are skipped.
    - **D:** After `break`, no more rounds happen.
