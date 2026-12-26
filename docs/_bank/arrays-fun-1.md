**Quick check.** With `f(a, 3)` this code printed `234`. Then the call was changed to `f(a, 2)`. What does it print now?

```cpp
void f(int b[], int n) {
    for (int i = 0; i < n; i++) b[i]++;
}
int main() {
    int a[3] = {1, 2, 3};
    f(a, 2);
    cout << a[0] << a[1] << a[2];
}
```

- **A.** `233`
- **B.** `234`
- **C.** `123`
- **D.** `223`

??? success "Show the answer"
    **A.** `233`

    The function changes the real array, but only 2 boxes. The last box stays 3.

    - **B:** This is the old output. The loop now stops after 2 boxes.
    - **C:** An array is not copied. The boxes do change.
    - **D:** Two boxes change, not one.
