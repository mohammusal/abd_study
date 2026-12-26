**Lab file:** `02_functions/05_default.cpp`

```cpp linenums="1"
--8<-- "labs/02_functions/05_default.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 7. Press ++f5++, then ++f10++ again and again. Look at `w` and `h` on the left.

??? example "Show the real output"
    ```text
    20 8 4.5
    ```

    4 x 5 = 20. Then `h` is missing, so it is 2: 4 x 2 = 8. `1.5` is a `double`, so the second function runs.

??? example "Watch how it works"
    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../../assets/functions/how-05-default-poster.png"
             aria-label="Video: how 05_default works, one line at a time">
        <source src="../../assets/functions/how-05-default.mp4" type="video/mp4">
      </video>
    </figure>

    The same steps in a table. Each row shows the boxes **after** that line.

    | Line | `w` | `h` | `r` | Comes back | Prints |
    | --- | --- | --- | --- | --- | --- |
    | 15 | 4 | 5 |  |  |  |
    | 7 |  |  |  | 20 |  |
    | 15 |  |  |  |  | `20` |
    | 16 | 4 | 2 |  |  |  |
    | 7 |  |  |  | 8 |  |
    | 16 |  |  |  |  | `8` |
    | 17 |  |  | 1.5 |  |  |
    | 11 |  |  |  | 4.5 |  |
    | 17 |  |  |  |  | `4.5` |

!!! try-it "Change and observe"
    **Change 1.** Make `h = 2` into `h = 10`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `area(1.5)` into `area(2.0)`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    20 40 4.5
    ```

    Only the second call uses the default value. The first call gives its own 5.

??? example "Show change 2"
    ```text
    20 8 6
    ```

    `2.0` is still a `double`. The answer is 6.0, but `cout` prints `6`.
