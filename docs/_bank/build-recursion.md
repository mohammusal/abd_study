**Lab file:** `03_recursion/build_phone_chain.cpp`

It must print this:

```text
Rounds of calls: 3
People who know: 15
Without you: 14
```

## 1. Run it

Open `03_recursion/build_phone_chain.cpp`. Press ++f5++.

```cpp linenums="1"
--8<-- "labs/03_recursion/build_phone_chain.cpp"
```

It runs, but it says 0 people know the news. Now you make it work.

??? note "I do not have this file"
    Open PowerShell. Type `cd C:\cpp\abd_study`, then `git pull`. Your own changes stay. More help: [get new files](../start/setup/#get-new-files-later).

## 2. Add three pieces

Write each piece under its number. Press ++f5++ after each one.

**Piece 1.** Inside `people`: call `people` with `rounds - 1`. Put **2 times** the answer in `others`.

??? tip "Hint for piece 1"
    A function can call itself: `x = 3 * f(n - 1);`

**Piece 2.** In `main`: call `people` with `rounds`. Put the answer in `all`.

??? tip "Hint for piece 2"
    A call with an answer looks like this: `x = add(2, 3);`

**Piece 3.** Print `Without you:` and `all - 1`.

??? tip "Hint for piece 3"
    You can do math inside `cout`: `cout << "Left: " << a - b << endl;`

## 3. Find the bug

Run it. It prints `People who know: 7`. But 1 + 2 + 4 + 8 = 15. The last 8 people are missing! Your pieces are fine. One line that **we** gave you is wrong.

1. Put a red dot on the line `return 1 + others;`.
2. Press ++f5++, then ++f10++ again and again. Look at `rounds` and `others` on the left.
3. `rounds` is 1, so this person calls 2 friends. What is in `others`?
4. Change one line. Run it again.

??? bug "Show the bug and the fix"
    **The bug:** `others` is 0, but it must be 2. The last friends call nobody, so `rounds` is 0. But they **know** the news! Each of them is 1 person, not 0.

    **Change this:**

    ```cpp
    if (rounds == 0) return 0;
    ```

    **To this:**

    ```cpp
    if (rounds == 0) return 1;
    ```

## 4. Check

It must print `People who know: 15`. Now change `rounds` in `main` to 4. First say the answer, then run it: 31. Take 3 points.

??? success "Show the finished code"
    ```cpp linenums="1"
    // Phone chain. School is closed tomorrow. You know the news.
    // You call 2 friends. Each friend calls 2 more, and so on.
    // After 3 rounds of calls, it should print "People who know: 15".
    #include <iostream>
    using namespace std;

    int people(int rounds) {
        if (rounds == 0) return 1;  // fixed
        int others = 0;
        // 1. Call people with rounds - 1. Put 2 times the answer in others.
        others = 2 * people(rounds - 1);

        return 1 + others;
    }

    int main() {
        int rounds = 3;
        int all = 0;
        cout << "Rounds of calls: " << rounds << endl;

        // 2. Call people with rounds. Put the answer in all.
        all = people(rounds);

        cout << "People who know: " << all << endl;
        // 3. Print "Without you: " and all - 1.
        cout << "Without you: " << all - 1 << endl;

        return 0;
    }
    ```
