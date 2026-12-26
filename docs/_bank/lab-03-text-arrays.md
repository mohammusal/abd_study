**Lab file:** `04_arrays/03_text.cpp`

```cpp linenums="1"
--8<-- "labs/04_arrays/03_text.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 10. Press ++f5++, then ++f10++ again and again. Look at `n` on the left.

??? example "Show the real output"
    ```text
    5 6
    He
    ```

    5 letters, but 6 boxes: one is for `\0`. Then `\0` goes in box 2, so the text ends there.

!!! try-it "Change and observe"
    **Change 1.** Make `"Hello"` into `"Hi all"`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `s[2] = '\0'` into `s[2] = 'L'`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    6 7
    Hi
    ```

    The space is a letter too. Box 2 was the space, and now the text ends there.

??? example "Show change 2"
    ```text
    5 6
    HeLlo
    ```

    Box 2 gets a new letter. The end mark is still in its old place.
