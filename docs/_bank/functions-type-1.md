**Quick check.** A function starts with `int half(int n)` and ends with `return n / 2.0;`. What is the data type of `half(5)`?

- **A.** `double`
- **B.** `float`
- **C.** `int`
- **D.** `void`

??? success "Show the answer"
    **C.** `int`

    The word before the name decides: `int`. So 2.5 is cut to 2.

    - **A:** `n / 2.0` is a `double`. But the function gives back an `int`.
    - **B:** There is no `float` in this function.
    - **D:** `void` means nothing comes back. Here a number comes back.
