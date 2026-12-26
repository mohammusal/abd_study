**Lab file:** `04_arrays/02_to_function.cpp`

```cpp linenums="1"
--8<-- "labs/04_arrays/02_to_function.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 8. Press ++f5++, then ++f10++ again and again. Look at `i` on the left.

??? example "Show the real output"
    ```text
    2 10 18
    ```

    `b` is the same array as `a`. So the boxes in `main` change, even with no `&`.

!!! try-it "Change and observe"
    **Change 1.** Make `doubleAll(a, 3)` into `doubleAll(a, 2)`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `b[i] * 2` into `b[0] * 2`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    2 10 9
    ```

    The loop stops after 2 boxes. The last box stays 9.

??? example "Show change 2"
    ```text
    2 4 4
    ```

    First `b[0]` becomes 2. Then the other boxes get 2 x 2.
