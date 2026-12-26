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

??? example "Watch how it works"
    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../../assets/loops/how-05-nested-poster.png"
             aria-label="Video: how 05_nested works, one line at a time">
        <source src="../../assets/loops/how-05-nested.mp4" type="video/mp4">
      </video>
    </figure>

    The same steps in a table. Each row shows the boxes **after** that line.

    | Line | `row` | `col` | Test | Prints |
    | --- | --- | --- | --- | --- |
    | 7 | 1 |  | 1 <= 3 true |  |
    | 8 | 1 | 1 | 1 <= 1 true |  |
    | 9 | 1 | 1 |  | `1` |
    | 8 | 1 | 2 | 2 <= 1 false |  |
    | 11 | 1 |  |  | new line |
    | 7 | 2 |  | 2 <= 3 true |  |
    | 8 | 2 | 1 | 1 <= 2 true |  |
    | 9 | 2 | 1 |  | `1` |
    | 8 | 2 | 2 | 2 <= 2 true |  |
    | 9 | 2 | 2 |  | `2` |
    | 8 | 2 | 3 | 3 <= 2 false |  |
    | 11 | 2 |  |  | new line |
    | ... |  |  |  | `123` |
    | 7 | 4 |  | 4 <= 3 false |  |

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
