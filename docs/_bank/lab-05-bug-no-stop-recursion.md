**Lab file:** `03_recursion/05_bug_no_stop.cpp`

```cpp linenums="1"
--8<-- "labs/03_recursion/05_bug_no_stop.cpp"
```

1. **Read** the comment. What should it print?
2. **Run** it with ++f5++. What is wrong?
3. **Find** the bug and fix it.

??? bug "Show the bug and the fix"
    **Now:** It crashes. The calls never stop, and the memory is full.

    **The bug:** **The Missing Stop.** After 1 comes 0, then -1, then -2. Nothing says stop.

    **Change this:**

    ```cpp
    return n + sum(n - 1);
    ```

    **To this:**

    ```cpp
    if (n == 0) return 0;
    return n + sum(n - 1);
    ```

    **Now it prints:** `10`
