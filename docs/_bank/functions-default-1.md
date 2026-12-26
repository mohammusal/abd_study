**Quick check.** What does it print?

```cpp
int f(int a, int b = 3, int c = 1) {
    return a + b * c;
}
int main() {
    cout << f(2) << " " << f(2, 5) << " " << f(2, 5, 2);
}
```

- **A.** `6 7 14`
- **B.** `2 7 12`
- **C.** `5 7 12`
- **D.** `5 5 12`

??? success "Show the answer"
    **C.** `5 7 12`

    2 + 3 x 1 = 5. Then 2 + 5 x 1 = 7. Then 2 + 5 x 2 = 12.

    - **A:** `*` goes before `+`.
    - **B:** A missing `b` is 3, not 0.
    - **D:** In `f(2, 5)`, the 5 goes to `b`. It takes the place of 3.
