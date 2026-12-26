**Quick check.** What does it print?

```cpp
cout << floor(5.9) + ceil(3.1);
cout << " " << pow(3, 2);
```

- **A.** `10 9`
- **B.** `8 9`
- **C.** `9 6`
- **D.** `9 9`

??? success "Show the answer"
    **D.** `9 9`

    `floor` goes down to 5. `ceil` goes up to 4. 5 + 4 = 9. And 3 x 3 = 9.

    - **A:** `floor(5.9)` is 5, not 6. It always goes down.
    - **B:** `ceil(3.1)` is 4, not 3. It always goes up.
    - **C:** `pow(3, 2)` is 3 x 3, not 3 x 2.
