**Lab file:** `02_functions/04_scope.cpp`

```cpp linenums="1"
--8<-- "labs/02_functions/04_scope.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 11. Press ++f5++, then ++f10++ again and again. Look at `x` on the left.

??? example "Show the real output"
    ```text
    6 2 6 2
    ```

    `show()` makes its own `x` each time: 5, then 6. The `x++` in `main` uses the `x` at the top: 1, then 2.

??? example "Watch how it works"
    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../../assets/functions/how-04-scope-poster.png"
             aria-label="Video: how 04_scope works, one line at a time">
        <source src="../../assets/functions/how-04-scope.mp4" type="video/mp4">
      </video>
    </figure>

    The same steps in a table. Each row shows the boxes **after** that line.

    | Line | x at the top | x in show | Prints |
    | --- | --- | --- | --- |
    | 15 | 1 |  |  |
    | 9 | 1 | 5 |  |
    | 10 | 1 | 6 |  |
    | 11 | 1 | 6 | `6` |
    | 12 | 1 |  |  |
    | 16 | 2 |  |  |
    | 17 | 2 |  | `2` |
    | 18 | 2 |  |  |
    | 9 | 2 | 5 |  |
    | 10 | 2 | 6 |  |
    | 11 | 2 | 6 | `6` |
    | 19 | 2 |  | `2` |

!!! try-it "Change and observe"
    **Change 1.** Make `int x = 5;` into `x = 5;`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `int x = 5;` into `static int x = 5;`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    6 7 6 6
    ```

    No `int` means no new box. Now everyone uses the `x` at the top.

??? example "Show change 2"
    ```text
    6 2 7 2
    ```

    A `static` box is made one time and keeps its value. The second call goes from 6 to 7.
