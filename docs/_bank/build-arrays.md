**Lab file:** `04_arrays/build_coldest_day.cpp`

It must print this:

```text
Day 1 is 12
Week: 12 9 14 5 8 11 7
Lowest 5 on day 4
```

## 1. Run it

Open `04_arrays/build_coldest_day.cpp`. Press ++f5++.

```cpp linenums="1"
--8<-- "labs/04_arrays/build_coldest_day.cpp"
```

It runs, but the week is empty and the lowest is 0. Now you make it work.

??? note "I do not have this file"
    Open PowerShell. Type `cd C:\cpp\abd_study`, then `git pull`. Your own changes stay. More help: [get new files](../start/setup/#get-new-files-later).

## 2. Add three pieces

Write each piece under its number. Press ++f5++ after each one.

**Piece 1.** In the loop: print `temp[i]` and a space.

??? tip "Hint for piece 1"
    For an array `a` it is `cout << a[i] << " ";`

**Piece 2.** If `temp[i]` is less than `low`, put it in `low`. Put `i` in `day`.

??? tip "Hint for piece 2"
    Two lines go in the `if`, so it needs `{ }`.

**Piece 3.** Print ` on day ` and `day + 1`. Box 0 is day 1.

??? tip "Hint for piece 3"
    You can do math inside `cout`: `cout << " of " << a + b;`

## 3. Find the bug

Run it. It prints `Lowest 0 on day 1`. But no day has 0! Your pieces are fine. One line that **we** gave you is wrong.

1. Put a red dot on the line `if (temp[i] < low) {`.
2. Press ++f5++, then ++f10++ again and again. Does the program ever go inside the `if`?
3. `low` is 0. Is 12 less than 0? Is any day less than 0?
4. Change one line. Run it again.

??? bug "Show the bug and the fix"
    **The bug:** `low` starts at 0, and all days are warmer than 0. So the `if` is never true. Start with a real day: the first one.

    **Change this:**

    ```cpp
    int low = 0;
    ```

    **To this:**

    ```cpp
    int low = temp[0];
    ```

## 4. Check

It must print `Lowest 5 on day 4`. Now change the 8 to 2. First say the answer, then run it: `Lowest 2 on day 5`. Take 3 points.

??? success "Show the finished code"
    ```cpp linenums="1"
    // Coldest day. An array has the temperature of 7 days.
    // It should print "Lowest 5 on day 4".
    #include <iostream>
    using namespace std;

    int main() {
        int temp[7] = {12, 9, 14, 5, 8, 11, 7};
        int low = temp[0];  // fixed
        int day = 0;

        cout << "Day " << day + 1 << " is " << temp[day] << endl;
        cout << "Week: ";
        for (int i = 0; i < 7; i++) {
            // 1. Print temp[i] and a space.
            cout << temp[i] << " ";

            // 2. If temp[i] is less than low, keep it in low. Keep i in day.
            if (temp[i] < low) {
                low = temp[i];
                day = i;
            }

        }
        cout << endl;

        cout << "Lowest " << low;
        // 3. Print " on day " and day + 1.
        cout << " on day " << day + 1;

        cout << endl;
        return 0;
    }
    ```
