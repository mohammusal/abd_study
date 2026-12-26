**Lab file:** `03_recursion/03_factorial.cpp`

```cpp linenums="1"
--8<-- "labs/03_recursion/03_factorial.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 9. Press ++f5++, then ++f10++ again and again. Look at `n` and `small` on the left.

??? example "Show the real output"
    ```text
    24
    ```

    Coming back: 1, then 2 x 1 = 2, then 3 x 2 = 6, then 4 x 6 = 24.

    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../assets/recursion/factorial-poster.png"
             aria-label="Video: calls go down, then come back">
        <source src="../assets/recursion/factorial.mp4" type="video/mp4">
      </video>
    </figure>

!!! try-it "Change and observe"
    **Change 1.** Make `n * small` into `n + small`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `return 1;` into `return 2;`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    10
    ```

    Now it adds: 1, then 2 + 1 = 3, then 3 + 3 = 6, then 4 + 6 = 10.

??? example "Show change 2"
    ```text
    48
    ```

    The last call gives 2, not 1. So the answer is two times bigger.
