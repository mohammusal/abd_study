**Lab file:** `02_functions/01_call.cpp`

```cpp linenums="1"
--8<-- "labs/02_functions/01_call.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 8. Press ++f5++, then ++f10++ again and again. Look at `a`, `b` and `sum` on the left.

??? example "Show the real output"
    ```text
    5 9 18
    ```

    The first call gives 5, and `x` keeps it. The next call uses that 5: 5 + 4 = 9. The last one is 9 + 9.

!!! try-it "Change and observe"
    **Change 1.** Make `add(x, 4)` into `add(x, x)`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `a + b` into `a - b`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    5 10 20
    ```

    Both inputs are now 5. So `y` is 10, and the last call is 10 + 10.

??? example "Show change 2"
    ```text
    -1 -5 0
    ```

    One change in the function changes every call: 2 - 3, then -1 - 4, then -5 - (-5).
