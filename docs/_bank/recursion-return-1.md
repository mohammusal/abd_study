**Quick check.** What does it print?

```cpp
int f(int n) {
    if (n == 0) return 5;
    return 2 + f(n - 1);
}
int main() {
    cout << f(3);
}
```

- **A.** `6`
- **B.** `5`
- **C.** `13`
- **D.** `11`

??? success "Show the answer"
    **D.** `11`

    `f(0)` is 5. Coming back, each call adds 2: 7, 9, 11.

    - **A:** Do not forget the 5 from the last call.
    - **B:** 5 is only `f(0)`. Three calls add 2 each.
    - **C:** `f(0)` gives 5. It does not add 2.
