**Lab file:** `01_loops/06_bug_sum.cpp`

```cpp linenums="1"
--8<-- "labs/01_loops/06_bug_sum.cpp"
```

1. **Read** the comment. What should it print?
2. **Run** it with ++f5++. What is wrong?
3. **Find** the bug and fix it.

??? bug "Show the bug and the fix"
    **Now:** It prints `6`

    **The bug:** **The Sneaky Semicolon.** The `;` after `for (...)` is an empty body. The loop does nothing 5 times, and `i` becomes 6. Then the `{ }` part runs one time and adds 6.

    **Change this:**

    ```cpp
    i++);
    ```

    **To this:**

    ```cpp
    i++)
    ```

    **Now it prints:** `15`
