**Lab file:** `02_functions/03_reference.cpp`

```cpp linenums="1"
--8<-- "labs/02_functions/03_reference.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 8. Press ++f5++, then ++f10++ again and again. Look at `a`, `b` and `keep` on the left.

??? example "Show the real output"
    ```text
    8 3
    ```

    `a` is another name for `x`, and `b` is another name for `y`. `keep` saves the 3 before it is lost.

??? example "Watch how it works"
    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../assets/functions/how-03-reference-poster.png"
             aria-label="Video: how 03_reference works, one line at a time">
        <source src="../assets/functions/how-03-reference.mp4" type="video/mp4">
      </video>
    </figure>

    The same steps in a table. Each row shows the boxes **after** that line.

    | Line | `x` | `y` | `a` | `b` | `keep` | Prints |
    | --- | --- | --- | --- | --- | --- | --- |
    | 13 | 3 | 8 |  |  |  |  |
    | 14 | 3 | 8 | 3 | 8 |  |  |
    | 7 | 3 | 8 | 3 | 8 | 3 |  |
    | 8 | 8 | 8 | 8 | 8 | 3 |  |
    | 9 | 8 | 3 | 8 | 3 | 3 |  |
    | 10 | 8 | 3 |  |  |  |  |
    | 15 | 8 | 3 |  |  |  | `8 3` |

!!! try-it "Change and observe"
    **Change 1.** Make `int &b)` into `int b)`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `int keep = a;` into `int keep = 0;`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    8 8
    ```

    Now `b` is a copy. `x` gets 8, but `y` never changes.

??? example "Show change 2"
    ```text
    8 0
    ```

    The old 3 is not saved. So `y` gets 0.
