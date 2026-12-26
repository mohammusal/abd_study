**Lab file:** `03_recursion/01_countdown.cpp`

```cpp linenums="1"
--8<-- "labs/03_recursion/01_countdown.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 8. Press ++f5++, then ++f10++ again and again. Look at `n` on the left.

??? example "Show the real output"
    ```text
    3 2 1 go
    ```

    Each call prints first, then calls with a smaller number. At 0 it stops.

!!! try-it "Change and observe"
    **Change 1.** Make `n == 0` into `n == 1`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `n - 1` into `n - 3`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    3 2 go
    ```

    Now it stops at 1, before the print.

??? example "Show change 2"
    ```text
    3 go
    ```

    The next call is `down(0)`, and that one stops.
