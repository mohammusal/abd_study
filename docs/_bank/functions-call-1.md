**Quick check.** What does it print?

```cpp
int twice(int n) {
    return n * 2;
}
int main() {
    cout << twice(3) + twice(twice(1));
}
```

- **A.** `8`
- **B.** `10`
- **C.** `12`
- **D.** `64`

??? success "Show the answer"
    **B.** `10`

    `twice(3)` is 6. Inside first: `twice(1)` is 2, then `twice(2)` is 4. 6 + 4 = 10.

    - **A:** You used `twice(1)` only one time. Its answer goes in again.
    - **C:** `twice(twice(1))` is 4, not 6.
    - **D:** The two answers are added. They are not put side by side.
