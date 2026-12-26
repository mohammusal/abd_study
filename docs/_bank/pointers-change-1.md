**Quick check.** With `int p` and `f(x)`, this code printed `4`. Now it uses a pointer. What does it print?

```cpp
void f(int *p) {
    *p = *p + 6;
}
int main() {
    int x = 4;
    f(&x);
    cout << x;
}
```

- **A.** `4`
- **B.** `6`
- **C.** `46`
- **D.** `10`

??? success "Show the answer"
    **D.** `10`

    The function gets the address of `x`. So `*p` is `x`, and 4 + 6 = 10.

    - **A:** This is the old output, with a copy.
    - **B:** The 6 is added to 4.
    - **C:** It adds. It does not put them side by side.
