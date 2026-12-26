**Lab file:** `04_arrays/05_sort.cpp`

```cpp linenums="1"
--8<-- "labs/04_arrays/05_sort.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 10. Press ++f5++, then ++f10++ again and again. Look at `a` and `j` on the left.

??? example "Show the real output"
    ```text
    2518 2158 1258
    ```

    In round 1 the 8 moves to the end. In round 2 the 5 finds its place. In round 3 the 2 does.

!!! try-it "Change and observe"
    **Change 1.** Make `a[j] > a[j + 1]` into `a[j] < a[j + 1]`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `i < 3` into `i < 1`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    5821 8521 8521
    ```

    One sign changes the order. Now the small numbers move to the right.

??? example "Show change 2"
    ```text
    2518
    ```

    Only one round. The biggest number is in place, but the rest is not sorted.
