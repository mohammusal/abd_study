**Lab file:** `01_loops/01_while.cpp`

```cpp linenums="1"
--8<-- "labs/01_loops/01_while.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 9. Press ++f5++, then ++f10++ again and again. Look at `i` on the left.

??? example "Show the real output"
    ```text
    1 3 5 end 7
    ```

    `i` goes 1, 3, 5, 7. The test `7 <= 5` is false, so the loop stops. `i` keeps the value 7.

??? example "Watch how it works"
    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../assets/loops/how-01-while-poster.png"
             aria-label="Video: how 01_while works, one line at a time">
        <source src="../assets/loops/how-01-while.mp4" type="video/mp4">
      </video>
    </figure>

    The same steps in a table. Each row shows the boxes **after** that line.

    | Line | `i` | Test | Prints |
    | --- | --- | --- | --- |
    | 7 | 1 |  |  |
    | 8 | 1 | 1 <= 5 true |  |
    | 9 | 1 |  | `1` |
    | 10 | 3 |  |  |
    | 8 | 3 | 3 <= 5 true |  |
    | 9 | 3 |  | `3` |
    | 10 | 5 |  |  |
    | 8 | 5 | 5 <= 5 true |  |
    | 9 | 5 |  | `5` |
    | 10 | 7 |  |  |
    | 8 | 7 | 7 <= 5 false |  |
    | 12 | 7 |  | `end 7` |

!!! try-it "Change and observe"
    **Change 1.** Make `i <= 5` into `i < 5`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `int i = 1;` into `int i = 9;`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    1 3 end 5
    ```

    Now 5 is not allowed in. One small `=` removes one round.

??? example "Show change 2"
    ```text
    end 9
    ```

    The first test is false. The body never runs.
