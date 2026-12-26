**Quick check.** What does it print?

```cpp
void change(int a) {
    a = a * 2;
    cout << a << " ";
}
int main() {
    int a = 7;
    change(a);
    cout << a;
}
```

- **A.** `14 7`
- **B.** `14 14`
- **C.** `7 7`
- **D.** `7 14`

??? success "Show the answer"
    **A.** `14 7`

    No `&`, so the function has a copy. The copy is 14. The `a` in `main` is still 7.

    - **B:** This is the answer with `int &a`.
    - **C:** The copy changes before it is printed.
    - **D:** The function prints first, and its copy is 14.
