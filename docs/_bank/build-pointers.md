**Lab file:** `05_pointers/build_send_money.cpp`

It must print this:

```text
Before: you 100, Sami 20
Sami had 20
After: you 70, Sami 50
```

## 1. Run it

Open `05_pointers/build_send_money.cpp`. Press ++f5++.

```cpp linenums="1"
--8<-- "labs/05_pointers/build_send_money.cpp"
```

It runs, but no money moves. Now you make it work.

??? note "I do not have this file"
    Open PowerShell. Type `cd C:\cpp\abd_study`, then `git pull`. Your own changes stay. More help: [get new files](../start/setup/#get-new-files-later).

## 2. Add three pieces

Write each piece under its number. Press ++f5++ after each one.

**Piece 1.** In `sendMoney`: add `amount` to the box that `to` points to.

??? tip "Hint for piece 1"
    `*p` is the box. To add 5 to it: `*p = *p + 5;`

**Piece 2.** In `main`: call `sendMoney`. Send 30 from `you` to `sami`.

??? tip "Hint for piece 2"
    The function wants addresses. `&x` is the address of `x`.

**Piece 3.** Print `After: you` and `you`, then `, Sami` and `sami`.

??? tip "Hint for piece 3"
    Look at the `Before` line. It is almost the same.

## 3. Find the bug

Run it. Sami has 50, but you still have 100. The bank made 30 from nothing! Your pieces are fine. One line that **we** gave you is wrong.

1. Put a red dot on the line `money = money - amount;`.
2. Press ++f5++, then ++f10++ one time. Look at `money` on the left. Then click the small arrow next to `from`.
3. `money` is 70. Is `*from` 70 too?
4. Change one line. Run it again.

??? bug "Show the bug and the fix"
    **The bug:** `money` is a **copy** of `*from`. The copy changes, but your box does not. Put the answer in `*from`.

    **Change this:**

    ```cpp
    money = money - amount;
    ```

    **To this:**

    ```cpp
    *from = money - amount;
    ```

## 4. Check

It must print `After: you 70, Sami 50`. Now send 45. First say the answer, then run it: `you 55, Sami 65`. Take 3 points.

??? success "Show the finished code"
    ```cpp linenums="1"
    // Send money. You have 100 and Sami has 20. You send him 30.
    // It should print "After: you 70, Sami 50".
    #include <iostream>
    using namespace std;

    void sendMoney(int *from, int *to, int amount) {
        cout << "Sami had " << *to << endl;
        int money = *from;
        *from = money - amount;  // fixed
        // 1. Add amount to the box that to points to.
        *to = *to + amount;

    }

    int main() {
        int you = 100, sami = 20;
        cout << "Before: you " << you << ", Sami " << sami << endl;

        // 2. Call sendMoney. Send 30 from you to sami.
        sendMoney(&you, &sami, 30);

        // 3. Print "After: you " and you, then ", Sami " and sami.
        cout << "After: you " << you << ", Sami " << sami << endl;

        return 0;
    }
    ```
