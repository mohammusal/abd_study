**Lab file:** `01_loops/04_break_continue.cpp`

```cpp linenums="1"
--8<-- "labs/01_loops/04_break_continue.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 8. Press ++f5++, then ++f10++ again and again. Look at `i` on the left.

??? example "Show the real output"
    ```text
    1 2 4
    ```

    3 is skipped by `continue`. At 5, `break` ends the loop, so 6 never happens.

??? example "Watch how it works"
    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../../assets/loops/how-04-break-continue-poster.png"
             aria-label="Video: how 04_break_continue works, one line at a time">
        <source src="../../assets/loops/how-04-break-continue.mp4" type="video/mp4">
      </video>
    </figure>

    The same steps in a table. Each row shows the boxes **after** that line.

    | Line | `i` | Test | Prints |
    | --- | --- | --- | --- |
    | 7 | 1 | 1 <= 6 true |  |
    | 8 | 1 | 1 == 3 false |  |
    | 11 | 1 | 1 == 5 false |  |
    | 14 | 1 |  | `1` |
    | ... |  |  | `2` |
    | 7 | 3 | 3 <= 6 true |  |
    | 8 | 3 | 3 == 3 true |  |
    | 9 | 3 |  |  |
    | 7 | 4 | 4 <= 6 true |  |
    | ... |  |  | `4` |
    | 7 | 5 | 5 <= 6 true |  |
    | 8 | 5 | 5 == 3 false |  |
    | 11 | 5 | 5 == 5 true |  |
    | 12 | 5 |  |  |
    | 16 |  |  | new line |

!!! try-it "Change and observe"
    **Change 1.** Make `continue;` into `break;`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `i == 5` into `i == 3`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    1 2
    ```

    Now the loop ends at 3. Nothing after 2 is printed.

??? example "Show change 2"
    ```text
    1 2 4 5 6
    ```

    At 3, `continue` runs first. So the `break` line is never reached.
