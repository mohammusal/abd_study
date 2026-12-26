**Lab file:** `01_loops/build_cash_machine.cpp`

It must print this:

```text
PIN: 1111
Wrong
PIN: 2222
Wrong
PIN: 3333
Wrong
Card blocked
```

You type the numbers yourself. **Click next to `PIN:` first.** Then type a number and press ++enter++.

## 1. Run it

Open `01_loops/build_cash_machine.cpp`. Press ++f5++.

```cpp linenums="1"
--8<-- "labs/01_loops/build_cash_machine.cpp"
```

It runs, but it only prints `PIN:` and does not wait for you. Now you make it work.

??? note "I do not have this file"
    Open PowerShell. Type `cd C:\cpp\abd_study`, then `git pull`. Your own changes stay. More help: [get new files](../../start/setup/#get-new-files-later).

## 2. Add three pieces

Write each piece under its number. Press ++f5++ after each one.

**Piece 1.** Read the number that the user types. Put it in `pin`.

??? tip "Hint for piece 1"
    `cin >>` reads a number. For a box `age` it is `cin >> age;`

**Piece 2.** If the PIN is wrong, print `Wrong` and a new line.

??? tip "Hint for piece 2"
    "Is not the same" is `!=`. Compare `pin` with `secret` in an `if`.

**Piece 3.** After the loop, print `Welcome` or `Card blocked`.

??? tip "Hint for piece 3"
    Use `if` and `else`. "Is the same" is `==`, with **two** signs.

## 3. Find the bug

Run it. Type `1111`, `2222`, `3333`. It asks for a **4th** PIN! Your pieces are fine. One line that **we** gave you is wrong.

1. Put a red dot on the line `while (tries <= 3 && pin != secret)`.
2. Press ++f5++, then ++f10++ again and again. Type a wrong PIN each time. Watch `tries` on the left.
3. Stop when `tries` is 3. He had 3 tries. Is the test still true?
4. Change one line. Run it again.

??? bug "Show the bug and the fix"
    **The bug:** `tries` starts at 0. So `tries <= 3` is true for 0, 1, 2 and 3. That is 4 rounds. One small `=` gives a thief one more try.

    **Change this:**

    ```cpp
    while (tries <= 3 && pin != secret) {
    ```

    **To this:**

    ```cpp
    while (tries < 3 && pin != secret) {
    ```

## 4. Check

Type three wrong PINs. It must stop after the 3rd. Run it again and type `1111`, then `4321`. It must print `Welcome`. Take 3 points.

??? success "Show the finished code"
    ```cpp linenums="1"
    // Cash machine. The user has 3 tries to type the right PIN: 4321.
    // It should print "Welcome", or "Card blocked" after 3 wrong tries.
    #include <iostream>
    using namespace std;

    int main() {
        int secret = 4321;
        int pin = 0;
        int tries = 0;

        while (tries < 3 && pin != secret) {  // fixed
            cout << "PIN: ";
            tries++;
            // 1. Read the number into pin.
            cin >> pin;

            // 2. If pin is wrong, print "Wrong" and a new line.
            if (pin != secret) {
                cout << "Wrong" << endl;
            }

        }

        // 3. If pin is right, print "Welcome". If not, print "Card blocked".
        if (pin == secret) {
            cout << "Welcome" << endl;
        } else {
            cout << "Card blocked" << endl;
        }

        return 0;
    }
    ```

??? example "Stuck? Watch the full build"
    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../../assets/loops/build-poster.png"
             aria-label="Video: Cash machine, from start to end">
        <source src="../../assets/loops/build.mp4" type="video/mp4">
      </video>
    </figure>
