# Three Loops

A **loop** repeats code. Each repeat is a **round**. Every loop has 4 parts:

![Start, test, body, change, then test again](../assets/loops/loop-path.png){ .lab-diagram width="640" }

If a part is missing or wrong, the loop is wrong.

## while: test first

<p class="exam-line"><strong>Exam:</strong> "What does it print?" Often you must know the last value too.</p>

![n goes 3, 2, 1, 0 and the loop stops at 0](../assets/loops/while-rounds.png){ .lab-diagram width="640" }

```cpp
int n = 3;
while (n > 0) {
    cout << n << " ";
    n--;
}
cout << "go";
```

| Round | n | n > 0 ? | Prints | n after |
| --- | --- | --- | --- | --- |
| 1 | 3 | true | `3` | 2 |
| 2 | 2 | true | `2` | 1 |
| 3 | 1 | true | `1` | 0 |
| - | 0 | false | `go` | 0 |

The last test is always **false**. Write that row too.

--8<-- "_bank/lab-01-while-loops.md"

--8<-- "_bank/loops-while-1.md"

--8<-- "_bank/loops-while-2.md"

## for: all on one line

<p class="exam-line"><strong>Exam:</strong> "How many rounds?" Or one sign is changed, and you find the new output.</p>

![i goes 2, 4, 6 and the loop stops at 8](../assets/loops/for-table.png){ .lab-diagram width="640" }

```cpp
for (int i = 2; i <= 6; i += 2) {
    cout << i << " ";
}
```

It prints `2 4 6`. The order is: start, **test, body, change**, test, body, change...

Look hard at `<` and `<=`. One sign is one round:

![i < 5 gives 4 rounds, i <= 5 gives 5 rounds](../assets/loops/off-by-one.png){ .lab-diagram width="640" }

--8<-- "_bank/lab-02-for-loops.md"

--8<-- "_bank/loops-for-1.md"

## do-while: body first

<p class="exam-line"><strong>Exam:</strong> The test is false from the start. Does it still print?</p>

![while tests first, do-while runs the body first](../assets/loops/test-first-or-last.png){ .lab-diagram width="640" }

```cpp
int x = 5;
do {
    cout << x << " ";
    x++;
} while (x < 3);
cout << x;
```

| Round | Prints | x after | x < 3 ? |
| --- | --- | --- | --- |
| 1 | `5` | 6 | false |
| - | `6` | 6 | |

The body runs **at least one time**. Do not forget the `;` after the test.

--8<-- "_bank/lab-03-do-while-loops.md"

--8<-- "_bank/loops-do-1.md"

## Next step

Use your loops: [build a cash machine](build.md).
