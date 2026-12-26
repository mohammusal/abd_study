**Quick check.** What does it print?

```cpp
int count = 0;
for (int a = 1; a <= 3; a++) {
    for (int b = 1; b <= 4; b++) {
        count++;
    }
}
cout << count;
```

- **A.** `7`
- **B.** `4`
- **C.** `3`
- **D.** `12`

??? success "Show the answer"
    **D.** `12`

    The outer loop runs 3 times. Each time, the inner loop runs 4 times. 3 x 4 = 12.

    - **A:** Do not add 3 and 4. The inner loop runs again for every `a`.
    - **B:** This is only one round of the outer loop.
    - **C:** This is only the number of outer rounds.
