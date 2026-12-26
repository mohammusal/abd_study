**Quick check.** This code printed `5`. Then `int n` was changed to `int &n`. What does it print now?

```cpp
void addOne(int &n) {
    n++;
}
int main() {
    int n = 5;
    addOne(n);
    addOne(n);
    cout << n;
}
```

- **A.** `5`
- **B.** `6`
- **C.** `8`
- **D.** `7`

??? success "Show the answer"
    **D.** `7`

    Now the function uses the box in `main`. Two calls add 1 two times.

    - **A:** This is the old output. `&` changes it.
    - **B:** There are two calls, not one.
    - **C:** Each call adds 1. Two calls add 2.
