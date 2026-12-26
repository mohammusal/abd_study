**Lab file:** `04_arrays/06_bug_range.cpp`

```cpp linenums="1"
--8<-- "labs/04_arrays/06_bug_range.cpp"
```

1. **Read** the comment. What should it print?
2. **Run** it with ++f5++. What is wrong?
3. **Find** the bug and fix it.

??? bug "Show the bug and the fix"
    **Now:** It may print 9, or a strange number. It looks at `a[4]`, and that box does not exist.

    **The bug:** **One Box Too Far.** 4 boxes have the numbers 0, 1, 2, 3. C++ does not warn you.

    **Change this:**

    ```cpp
    i <= 4
    ```

    **To this:**

    ```cpp
    i < 4
    ```

    **Now it prints:** `9`
