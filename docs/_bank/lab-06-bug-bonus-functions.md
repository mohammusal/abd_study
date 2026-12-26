**Lab file:** `02_functions/06_bug_bonus.cpp`

```cpp linenums="1"
--8<-- "labs/02_functions/06_bug_bonus.cpp"
```

1. **Read** the comment. What should it print?
2. **Run** it with ++f5++. What is wrong?
3. **Find** the bug and fix it.

??? bug "Show the bug and the fix"
    **Now:** It prints `10`

    **The bug:** **The Lost Copy.** The function adds 5 to its own copy. Then the copy is gone, and `main` still has 10.

    **Change this:**

    ```cpp
    int score)
    ```

    **To this:**

    ```cpp
    int &score)
    ```

    **Now it prints:** `15`
