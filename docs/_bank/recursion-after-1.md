**Quick check.** What does it print?

```cpp
void f(int n) {
    if (n == 0) return;
    f(n - 1);
    cout << n * 2 << " ";
}
int main() {
    f(3);
}
```

- **A.** `2 4 6`
- **B.** `6 4 2`
- **C.** `0 2 4 6`
- **D.** `6`

??? success "Show the answer"
    **A.** `2 4 6`

    The print waits for the smaller call. So `f(1)` prints first: 2, then 4, then 6.

    - **B:** This is the order when the print is before the call.
    - **C:** `f(0)` stops at `return`. It prints nothing.
    - **D:** Every call prints when it finishes, not only the first.
