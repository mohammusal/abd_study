**Lab file:** `03_recursion/02_print_after.cpp`

```cpp linenums="1"
--8<-- "labs/03_recursion/02_print_after.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 9. Press ++f5++, then ++f10++ again and again. Look at `n` on the left.

??? example "Show the real output"
    ```text
    1 2 3 4 end
    ```

    Every call waits. `up(1)` finishes first, so 1 is printed first.

!!! try-it "Change and observe"
    **Change 1.** Make `up(4)` into `up(2)`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `n == 0` into `n == 2`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    1 2 end
    ```

    Only two calls print. The smaller one is still first.

??? example "Show change 2"
    ```text
    3 4 end
    ```

    It stops at 2 without a print. Then 3 and 4 finish.
