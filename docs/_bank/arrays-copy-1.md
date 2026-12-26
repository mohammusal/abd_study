**Quick check.** Which line is wrong?

```cpp linenums="1"
int a[3] = {1, 2, 3};
int b[3];
b = a;
cout << b[0] << a[2];
```

- **A.** Line 1
- **B.** Line 2
- **C.** Line 3
- **D.** Line 4

??? success "Show the answer"
    **C.** Line 3

    You cannot copy an array with `=`. Use a loop: `b[i] = a[i];`

    - **A:** 3 boxes and 3 values. This is fine.
    - **B:** An array can be made with no values. Fill it before you read it.
    - **D:** `b[0]` and `a[2]` are real boxes.

    Fixed code:

    ```cpp
    int a[3] = {1, 2, 3};
    int b[3];
    for (int i = 0; i < 3; i++) b[i] = a[i];
    cout << b[0] << a[2];
    ```
