**Quick check.** What does it print?

```cpp
char s[] = "code";
cout << sizeof(s) << s[3];
```

- **A.** `4e`
- **B.** `4d`
- **C.** `5d`
- **D.** `5e`

??? success "Show the answer"
    **D.** `5e`

    4 letters and the end mark make 5 boxes. `s[3]` is the fourth letter: `e`.

    - **A:** Do not forget the box for `\0`.
    - **B:** Count from 0: c is 0, o is 1, d is 2, e is 3.
    - **C:** 5 is right. But `d` is `s[2]`.
