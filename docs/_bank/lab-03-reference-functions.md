**Lab file:** `02_functions/03_reference.cpp`

```cpp linenums="1"
--8<-- "labs/02_functions/03_reference.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 8. Press ++f5++, then ++f10++ again and again. Look at `a`, `b` and `keep` on the left.

??? example "Show the real output"
    ```text
    8 3
    ```

    `a` is another name for `x`, and `b` is another name for `y`. `keep` saves the 3 before it is lost.

!!! try-it "Change and observe"
    **Change 1.** Make `int &b)` into `int b)`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `int keep = a;` into `int keep = 0;`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    8 8
    ```

    Now `b` is a copy. `x` gets 8, but `y` never changes.

??? example "Show change 2"
    ```text
    8 0
    ```

    The old 3 is not saved. So `y` gets 0.
