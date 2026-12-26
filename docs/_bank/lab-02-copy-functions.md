**Lab file:** `02_functions/02_copy.cpp`

```cpp linenums="1"
--8<-- "labs/02_functions/02_copy.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 8. Press ++f5++, then ++f10++ again and again. Look at `n` on the left.

??? example "Show the real output"
    ```text
    in 15
    main 5
    ```

    The function changes its own copy. The box in `main` is still 5.

??? example "Watch how it works"
    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../assets/functions/how-02-copy-poster.png"
             aria-label="Video: how 02_copy works, one line at a time">
        <source src="../assets/functions/how-02-copy.mp4" type="video/mp4">
      </video>
    </figure>

    The same steps in a table. Each row shows the boxes **after** that line.

    | Line | n in main | n in addTen | Prints |
    | --- | --- | --- | --- |
    | 12 | 5 |  |  |
    | 13 | 5 | 5 |  |
    | 7 | 5 | 15 |  |
    | 8 | 5 | 15 | `in 15` |
    | 9 | 5 |  |  |
    | 14 | 5 |  | `main 5` |

!!! try-it "Change and observe"
    **Change 1.** Make `int n)` into `int &n)`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `int n = 5;` into `int n = 20;`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    in 15
    main 15
    ```

    With `&` there is only one box. So `main` sees the change.

??? example "Show change 2"
    ```text
    in 30
    main 20
    ```

    It is still a copy. The function has 30, and `main` keeps 20.
