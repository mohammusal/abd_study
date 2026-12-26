**Lab file:** `01_loops/04_break_continue.cpp`

```cpp linenums="1"
--8<-- "labs/01_loops/04_break_continue.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 8. Press ++f5++, then ++f10++ again and again. Look at `i` on the left.

??? example "Show the real output"
    ```text
    1 2 4
    ```

    3 is skipped by `continue`. At 5, `break` ends the loop, so 6 never happens.

!!! try-it "Change and observe"
    **Change 1.** Make `continue;` into `break;`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `i == 5` into `i == 3`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    1 2
    ```

    Now the loop ends at 3. Nothing after 2 is printed.

??? example "Show change 2"
    ```text
    1 2 4 5 6
    ```

    At 3, `continue` runs first. So the `break` line is never reached.
