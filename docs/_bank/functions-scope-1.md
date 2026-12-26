**Quick check.** What does it print?

```cpp
int x = 4;
void f(int y) {
    x = x + y;
}
int main() {
    f(2);
    int x = 3;
    f(x);
    cout << x << " " << ::x;
}
```

- **A.** `9 9`
- **B.** `3 9`
- **C.** `3 6`
- **D.** `6 9`

??? success "Show the answer"
    **B.** `3 9`

    `f` always uses the `x` at the top: 4 + 2 = 6, then 6 + 3 = 9. The `x` in `main` stays 3.

    - **A:** `main` has its own `x`, and it is 3.
    - **C:** `f` runs two times. The second call adds 3 more.
    - **D:** After `int x = 3;`, the name `x` in `main` means the new box.
