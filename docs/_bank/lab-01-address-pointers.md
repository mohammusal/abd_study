**Lab file:** `05_pointers/01_address.cpp`

```cpp linenums="1"
--8<-- "labs/05_pointers/01_address.cpp"
```

1. **Predict** the output. Write it on paper.
2. **Run** it with ++f5++. Were you right? Take 1 point.
3. **Watch** it: put a red dot on line 9. Press ++f5++, then ++f10++ again and again. Look at `x` and `p` (click the small arrow to see `*p`) on the left.

??? example "Show the real output"
    ```text
    7 7 20
    ```

    `*p` and `x` are the same box. If one changes, the other one does too.

    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../assets/pointers/address-poster.png"
             aria-label="Video: change one, and both change">
        <source src="../assets/pointers/address.mp4" type="video/mp4">
      </video>
    </figure>

!!! try-it "Change and observe"
    **Change 1.** Make `*p + 2` into `*p * 2`

    My prediction: <span class="predict">&nbsp;</span>

    **Change 2.** Make `x = 20;` into `x++;`

    My prediction: <span class="predict">&nbsp;</span>

    Put the first code back after each change.

??? example "Show change 1"
    ```text
    10 10 20
    ```

    The first `*` in `*p * 2` opens the box. The second one multiplies: 5 x 2.

??? example "Show change 2"
    ```text
    7 7 8
    ```

    `x` goes from 7 to 8. `*p` is the same box, so it shows 8.
