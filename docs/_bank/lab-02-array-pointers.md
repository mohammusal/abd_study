**Lab file:** `05_pointers/02_array.cpp`

```cpp linenums="1"
--8<-- "labs/05_pointers/02_array.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 10. Press ++f5++, then ++f10++ again and again. Look at `p` on the left.

??? example "Show the real output"
    ```text
    10 30 40 31
    ```

    `p += 2` moves 2 boxes, to 30. `*(p + 1)` is the next box: 40. But `*p + 1` is 30 + 1.

!!! try-it "Change and observe"
    **Change 1.** Make `p += 2` into `p++`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `*(p + 1)` into `*(p - 1)`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    10 20 30 21
    ```

    Now `p` moves only 1 box, to 20.

??? example "Show change 2"
    ```text
    10 30 20 31
    ```

    `p - 1` is one box to the left.
