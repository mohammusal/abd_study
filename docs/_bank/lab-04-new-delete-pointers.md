**Lab file:** `05_pointers/04_new_delete.cpp`

```cpp linenums="1"
--8<-- "labs/05_pointers/04_new_delete.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 9. Press ++f5++, then ++f10++ again and again. Look at `p` and `q` on the left.

??? example "Show the real output"
    ```text
    9 4
    ```

    `q` points to the same box as `p`. So `*q = 9` changes `*p`. Then `r` gets 3 new boxes: 1 + 3 = 4.

!!! try-it "Change and observe"
    **Change 1.** Make `*q = 9;` into `*q = *p + 1;`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `r[0] + r[2]` into `*r + *(r + 1)`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    6 4
    ```

    `*p` is 5. The same box gets 6.

??? example "Show change 2"
    ```text
    9 3
    ```

    `*r` is the first box and `*(r + 1)` is the second: 1 + 2.
