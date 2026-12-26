**Lab file:** `01_loops/03_do_while.cpp`

```cpp linenums="1"
--8<-- "labs/01_loops/03_do_while.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 9. Press ++f5++, then ++f10++ again and again. Look at `i` on the left.

??? example "Show the real output"
    ```text
    8 end 9
    ```

    The body runs before the test. It prints 8, and `i` becomes 9. Then `9 <= 5` is false.

??? example "Watch how it works"
    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../assets/loops/how-03-do-while-poster.png"
             aria-label="Video: how 03_do_while works, one line at a time">
        <source src="../assets/loops/how-03-do-while.mp4" type="video/mp4">
      </video>
    </figure>

    The same steps in a table. Each row shows the boxes **after** that line.

    | Line | `i` | Test | Prints |
    | --- | --- | --- | --- |
    | 7 | 8 |  |  |
    | 9 | 8 |  | `8` |
    | 10 | 9 |  |  |
    | 11 | 9 | 9 <= 5 false |  |
    | 12 | 9 |  | `end 9` |

!!! try-it "Change and observe"
    **Change 1.** Make `int i = 8;` into `int i = 4;`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `i <= 5` into `i <= 9`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    4 5 end 6
    ```

    After 4, `i` is 5 and the test is true. After 5, `i` is 6 and it stops.

??? example "Show change 2"
    ```text
    8 9 end 10
    ```

    After 8, `i` is 9 and the test is true. So there is one more round.
