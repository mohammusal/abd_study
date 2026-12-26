**Lab file:** `05_pointers/03_parameter.cpp`

```cpp linenums="1"
--8<-- "labs/05_pointers/03_parameter.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 7. Press ++f5++, then ++f10++ again and again. Look at `p` and `n` on the left.

??? example "Show the real output"
    ```text
    11 3
    ```

    `p` has the address of `x`, so `x` really changes: 8, then 11. `n` is a copy of `y`, so `y` stays 3.

!!! try-it "Change and observe"
    **Change 1.** Make `*p = *p + n;` into `*p = n;`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `y = 3` into `y = 10`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    3 3
    ```

    Now `x` gets the value 3. The second call puts 3 again.

??? example "Show change 2"
    ```text
    25 10
    ```

    Each call adds 10: 5, 15, 25.
