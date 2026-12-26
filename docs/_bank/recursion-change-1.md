**Quick check.** This code printed `10`. Then `n == 0` was changed to `n == 2`. What does it print now?

```cpp
int f(int n) {
    if (n == 2) return 0;
    return n + f(n - 1);
}
int main() {
    cout << f(4);
}
```

- **A.** `10`
- **B.** `7`
- **C.** `9`
- **D.** `4`

??? success "Show the answer"
    **B.** `7`

    Now it stops at 2 and gives 0. So 4 + 3 + 0 = 7.

    - **A:** This is the old output: 4 + 3 + 2 + 1.
    - **C:** At 2 it gives 0, not 2.
    - **D:** `f(3)` adds 3 too.
