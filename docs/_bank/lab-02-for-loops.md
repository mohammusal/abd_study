**Lab file:** `01_loops/02_for.cpp`

```cpp linenums="1"
--8<-- "labs/01_loops/02_for.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 9. Press ++f5++, then ++f10++ again and again. Look at `i` and `sum` on the left.

??? example "Show the real output"
    ```text
    1 3 6 10
    ```

    `sum` grows: 0+1, 1+2, 3+3, 6+4. The print is inside the loop, so you see every step.

!!! try-it "Change and observe"
    **Change 1.** Make `i++` into `i += 2`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `int i = 1;` into `int i = 0;`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    1 4
    ```

    Now `i` is only 1 and 3. So `sum` is 1, then 1+3.

??? example "Show change 2"
    ```text
    0 1 3 6 10
    ```

    One more round at the start. It adds 0 and prints 0.
