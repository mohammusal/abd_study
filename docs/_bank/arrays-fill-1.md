**Quick check.** What does it print?

```cpp
int a[5] = {3, 1};
int s = 0;
for (int i = 0; i < 5; i++) s += a[i];
cout << s << " " << a[4];
```

- **A.** `4 1`
- **B.** It does not compile
- **C.** `4 0`
- **D.** `5 0`

??? success "Show the answer"
    **C.** `4 0`

    Only two values are given. The other boxes are 0. So the sum is 3 + 1 = 4.

    - **A:** `a[4]` is the last box, not the last value you wrote.
    - **B:** Fewer values than boxes is fine.
    - **D:** 3 + 1 is 4. The number 5 is the size.
