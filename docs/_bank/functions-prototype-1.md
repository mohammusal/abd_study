**Quick check.** The function is below `main`. Which line is missing, so that it prints `8`?

```cpp
____
int main() {
    cout << twice(4);
}
int twice(int n) {
    return n * 2;
}
```

- **A.** `int twice(int);`
- **B.** `int twice(int)`
- **C.** `twice(int);`
- **D.** `void twice(int);`

??? success "Show the answer"
    **A.** `int twice(int);`

    A prototype is the first line of the function with a `;`. The name `n` is not needed.

    - **B:** The `;` is missing.
    - **C:** The return type is missing.
    - **D:** The function gives back an `int`, so `void` is wrong.
