**Quick check.** What does it print?

```cpp
void f(int n) {
    cout << n % 10;
    if (n >= 10) f(n / 10);
}
int main() {
    f(123);
}
```

- **A.** `123`
- **B.** `6`
- **C.** `321`
- **D.** `3`

??? success "Show the answer"
    **C.** `321`

    `n % 10` is the last digit. So 3 is first, then 2 from 12, then 1.

    - **A:** The last digit is printed first.
    - **B:** The digits are printed, not added.
    - **D:** 123 is bigger than 10, so it calls again.
