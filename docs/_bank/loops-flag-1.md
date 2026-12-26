**Quick check.** What does it print?

```cpp
bool found = false;
int i = 5;
while (!found) {
    i++;
    if (i % 4 == 0) found = true;
}
cout << i;
```

- **A.** `4`
- **B.** `7`
- **C.** `8`
- **D.** `9`

??? success "Show the answer"
    **C.** `8`

    `i` is 6, 7, 8. Then `8 % 4` is 0, so `found` is true and the loop stops.

    - **A:** `i` starts at 5 and goes up. It never gets to 4.
    - **B:** `7 % 4` is 3, not 0. There is one more round.
    - **D:** The loop stops right after 8. There is no `i++` after that.
