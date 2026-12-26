# Warm-Up

15 quick questions on what you already know. Take 30 minutes.

- Write your answer first. Then open the answer.
- **12 or more right?** Great. Go to [How to Trace](how-to-trace.md).
- **Wrong answer?** Read only the note it links to.

--8<-- "_bank/quiz-warmup.md"

## Short notes

Open a note only if you need it.

??? note "Note 1: Whole-number division"
    <a id="note-1"></a>`7 / 2` is 3. Two `int` numbers give an `int`, so the rest is cut off. `7 % 2` gives the rest: 1.

??? note "Note 2: When a double joins"
    <a id="note-2"></a>If one side is a `double`, the result is a `double`. `5 / 2.0` is 2.5.

??? note "Note 3: Saving a double in an int"
    <a id="note-3"></a>The part after the point is cut off. `int x = 3.9;` keeps 3. C++ does not round.

??? note "Note 4: A char is also a number"
    <a id="note-4"></a>`'A'` is 65 inside. `'A' + 1` is 66, an `int`. Save it in a `char` and it is `'B'`.

??? note "Note 5: a++ and ++a"
    <a id="note-5"></a>`a++` uses the old value, then adds 1. `++a` adds 1, then uses the new value.

??? note "Note 6: Which goes first"
    <a id="note-6"></a>First `( )`. Then `*`, `/`, `%`, from left to right. Then `+` and `-`.

??? note "Note 7: Digits after the point"
    <a id="note-7"></a>`fixed << setprecision(2)` prints two digits after the point. Without `fixed`, the 2 counts all digits.

    !!! class-code "Class code and modern code"
        Some class slides show `setprecision` without `fixed` and still get two digits after the point. On your compiler, add `fixed`.

??? note "Note 8: How cin reads"
    <a id="note-8"></a>`cin >>` skips spaces. For an `int`, it reads digits and stops at the first other sign.

??? note "Note 9: = and =="
    <a id="note-9"></a>`=` saves a value. `==` asks if two values are equal. In a test you nearly always want `==`.

??? note "Note 10: Tests are 1 or 0"
    <a id="note-10"></a>True prints 1 and false prints 0. To test between two numbers, write `1 < x && x < 5`. Never write `1 < x < 5`.

??? note "Note 11: Which if gets the else"
    <a id="note-11"></a>`else` belongs to the nearest `if` above it. Spaces do not matter. Use `{ }` to be clear.

??? note "Note 12: switch and break"
    <a id="note-12"></a>`switch` jumps to the right `case`. Then it runs down until it meets a `break`.

??? note "Note 13: const"
    <a id="note-13"></a>A `const` value is set one time. After that, no line can change it.

??? note "Note 14: ; after if"
    <a id="note-14"></a>`if (test);` is a finished `if` that does nothing. The next line always runs.

??? note "Note 15: && and ||"
    <a id="note-15"></a>`&&` means and: both sides must be true. `||` means or: one true side is enough.

??? note "Note 16: More small facts from your slides"
    | Code | What it means |
    | --- | --- |
    | `2box`, `my box`, `int` | Bad names. No digit first, no space, no C++ word. |
    | `static_cast<double>(7) / 2` | 7 becomes 7.0 first, so the answer is 3.5. |
    | `x > 5 ? 1 : 2` | If true, take 1. If false, take 2. |
    | `setw(5)` | The next print takes 5 places. |
    | `cin.get(c)` | Reads one letter. A space counts too. |
    | `"Air" < "Bill"` | With `string`, compare letter by letter: A is before B. |

## Old class code

!!! class-code "Class code and modern code"
    Your class sheets use `#include <iostream.h>` and `void main()`. Your compiler does not accept them. Write `#include <iostream>`, `using namespace std;` and `int main()`.
