**Lab file:** `04_arrays/04_grid.cpp`

```cpp linenums="1"
--8<-- "labs/04_arrays/04_grid.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 11. Press ++f5++, then ++f10++ again and again. Look at `r`, `c` and `sum` on the left.

??? example "Show the real output"
    ```text
    6 21
    ```

    Row 0 is 1 + 2 + 3 = 6. `sum` does not start again, so row 1 adds 15 more.

!!! try-it "Change and observe"
    **Change 1.** Make `m[r][c]` into `m[0][c]`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `c < 3` into `c < 2`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    6 12
    ```

    Now it adds row 0 two times.

??? example "Show change 2"
    ```text
    3 12
    ```

    The last column is left out: 1 + 2, then + 4 + 5.
