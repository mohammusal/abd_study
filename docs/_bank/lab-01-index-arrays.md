**Lab file:** `04_arrays/01_index.cpp`

```cpp linenums="1"
--8<-- "labs/04_arrays/01_index.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 9. Press ++f5++, then ++f10++ again and again. Look at `a` (click the small arrow to open it) on the left.

??? example "Show the real output"
    ```text
    4 7 11 0 10
    ```

    `a[2]` is 4 + 7 = 11, and `a[4]` is 11 - 1 = 10. Nobody gave `a[3]` a value, so it is 0.

    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../assets/arrays/index-poster.png"
             aria-label="Video: the boxes fill up">
        <source src="../assets/arrays/index.mp4" type="video/mp4">
      </video>
    </figure>

!!! try-it "Change and observe"
    **Change 1.** Make `{4, 7}` into `{4}`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `i < 5` into `i < 3`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    4 0 4 0 3
    ```

    Now `a[1]` is 0 too. So `a[2]` is 4 + 0.

??? example "Show change 2"
    ```text
    4 7 11
    ```

    The array is the same. The loop shows only boxes 0, 1 and 2.
