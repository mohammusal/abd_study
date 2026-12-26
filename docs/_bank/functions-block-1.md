**Quick check.** What does it print?

```cpp
int x = 3, y = 6;
{
    int x = 20;
    x++;
    y++;
    cout << x << " " << y << " ";
}
cout << x << " " << y;
```

- **A.** `21 7 21 7`
- **B.** `21 7 3 6`
- **C.** `4 7 4 7`
- **D.** `21 7 3 7`

??? success "Show the answer"
    **D.** `21 7 3 7`

    `int x` makes a new box inside the `{ }`. `y` has no `int` there, so the real `y` changes.

    - **A:** The box with 21 is gone after the `}`. The first `x` is still 3.
    - **B:** There is only one `y`. It stays 7.
    - **C:** `x++` changes the new box with 20, not the box with 3.
