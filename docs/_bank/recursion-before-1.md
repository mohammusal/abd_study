**Quick check.** What does it print?

```cpp
void f(int n) {
    if (n == 0) return;
    cout << n;
    f(n - 2);
}
int main() {
    f(6);
}
```

- **A.** `246`
- **B.** `6420`
- **C.** `642`
- **D.** `654321`

??? success "Show the answer"
    **C.** `642`

    It prints, then calls with 2 less: 6, 4, 2. At 0 it stops before the print.

    - **A:** The print is before the call. So the big number is first.
    - **B:** At 0, `return` runs before `cout`.
    - **D:** `n - 2` takes 2 away each time.
