**Lab file:** `05_pointers/05_bug_empty.cpp`

```cpp linenums="1"
--8<-- "labs/05_pointers/05_bug_empty.cpp"
```

1. **Read** the comment. What should it print?
2. **Run** it with ++f5++. What is wrong?
3. **Find** the bug and fix it.

??? bug "Show the bug and the fix"
    **Now:** It crashes and prints nothing.

    **The bug:** **The Empty Pointer.** `nullptr` means "no box". You cannot put 8 in a box that is not there.

    **Change this:**

    ```cpp
    int *p = nullptr;
    ```

    **To this:**

    ```cpp
    int *p = &x;
    ```

    **Now it prints:** `8`
