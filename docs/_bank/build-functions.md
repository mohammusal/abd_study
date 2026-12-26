**Lab file:** `02_functions/build_shop_bill.cpp`

It must print this:

```text
Shoes 150, shirt 50
Total 200
You save 20
Pay 180
```

## 1. Run it

Open `02_functions/build_shop_bill.cpp`. Press ++f5++.

```cpp linenums="1"
--8<-- "labs/02_functions/build_shop_bill.cpp"
```

It runs, but the total is only the shoes, and there is no `Pay` line. Now you make it work.

??? note "I do not have this file"
    Open PowerShell. Type `cd C:\cpp\abd_study`, then `git pull`. Your own changes stay. More help: [get new files](../../start/setup/#get-new-files-later).

## 2. Add three pieces

Write each piece under its number. Press ++f5++ after each one.

**Piece 1.** Add `shirt` to `total`.

??? tip "Hint for piece 1"
    `+=` adds to a box. For a box `age` it is `age += 5;`

**Piece 2.** Call `discount` with `total`. Put the answer in `save`.

??? tip "Hint for piece 2"
    A call with an answer looks like this: `x = add(2, 3);`

**Piece 3.** Print `Pay` and what is left: `total - save`.

??? tip "Hint for piece 3"
    You can do math inside `cout`: `cout << "Left " << a - b << endl;`

## 3. Find the bug

Run it. It prints `You save 0` and `Pay 200`. You save nothing! Your pieces are fine. One line that **we** gave you is wrong.

1. Put a red dot on the line `double part = 10 / 100;`.
2. Press ++f5++, then ++f10++ one time. Watch `part` on the left.
3. 10% is 0.1. What is in `part`?
4. Change one line. Run it again.

??? bug "Show the bug and the fix"
    **The bug:** `10` and `100` are whole numbers (`int`). So `10 / 100` cuts off the `.1` and gives 0. The box `part` is a `double`, but it is too late: the 0 is already there.

    **Change this:**

    ```cpp
    double part = 10 / 100;
    ```

    **To this:**

    ```cpp
    double part = 10.0 / 100;
    ```

## 4. Check

It must print `You save 20` and `Pay 180`. Now change the shoes to 250. First say the answer, then run it: `You save 30`, `Pay 270`. Take 3 points.

??? success "Show the finished code"
    ```cpp linenums="1"
    // Shop bill. Shoes cost 150 and a shirt costs 50. Today you save 10%.
    // It should print "You save 20" and "Pay 180".
    #include <iostream>
    using namespace std;

    double discount(double price) {
        double part = 10.0 / 100;  // fixed
        return price * part;
    }

    int main() {
        double shoes = 150, shirt = 50;
        cout << "Shoes " << shoes << ", shirt " << shirt << endl;

        double total = shoes;
        // 1. Add shirt to total.
        total += shirt;

        cout << "Total " << total << endl;

        double save = 0;
        // 2. Call discount with total. Put the answer in save.
        save = discount(total);

        cout << "You save " << save << endl;
        // 3. Print "Pay " and total - save.
        cout << "Pay " << total - save << endl;

        return 0;
    }
    ```

??? example "Stuck? Watch the full build"
    <figure class="lab-media">
      <video class="lab-video" controls muted playsinline preload="metadata"
             poster="../../assets/functions/build-poster.png"
             aria-label="Video: Shop bill, from start to end">
        <source src="../../assets/functions/build.mp4" type="video/mp4">
      </video>
    </figure>
