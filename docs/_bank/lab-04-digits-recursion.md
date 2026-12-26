**Lab file:** `03_recursion/04_digits.cpp`

```cpp linenums="1"
--8<-- "labs/03_recursion/04_digits.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 7. Press ++f5++, then ++f10++ again and again. Look at `n` on the left.

??? example "Show the real output"
    ```text
    13
    ```

    2 + digitSum(47), then 7 + digitSum(4), then 4. So 2 + 7 + 4 = 13.

!!! try-it "Change and observe"
    **Change 1.** Make `return n;` into `return 1;`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `n % 10 +` into `1 +`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    10
    ```

    The last call gives 1, not 4. So 2 + 7 + 1 = 10.

??? example "Show change 2"
    ```text
    6
    ```

    Each step adds 1, not the digit. The last call gives 4. So 1 + 1 + 4 = 6.
