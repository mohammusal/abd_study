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

    | Round | i | i <= 5 ? | Prints | i after |
    | --- | --- | --- | --- | --- |
    | 1 | 1 | true | `1` | 3 |
    | 2 | 3 | true | `3` | 5 |
    | 3 | 5 | true | `5` | 7 |
    | - | 7 | false | `end 7` | 7 |

    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../assets/loops/while-poster.png"
             aria-label="Video: press F10 and watch i go 1, 3, 5, 7">
        <source src="../assets/loops/while.mp4" type="video/mp4">
      </video>
    </figure>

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
