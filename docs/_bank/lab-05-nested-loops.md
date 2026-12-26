**Lab file:** `01_loops/05_nested.cpp`

```cpp linenums="1"
--8<-- "labs/01_loops/05_nested.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 9. Press ++f5++, then ++f10++ again and again. Look at `row` and `col` on the left.

??? example "Show the real output"
    ```text
    1
    12
    123
    ```

    Row 1 has 1 round of the inner loop, row 2 has 2, and row 3 has 3. `col` starts at 1 again for every row.

!!! try-it "Change and observe"
    **Change 1.** Make `col <= row` into `col <= 3`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `cout << col;` into `cout << row;`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    123
    123
    123
    ```

    Now every row has 3 rounds. The triangle becomes a square.

??? example "Show change 2"
    ```text
    1
    22
    333
    ```

    The number of rounds is the same. But now it prints the row number.
