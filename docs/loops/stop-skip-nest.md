# Stop, Skip, Nest

Two words change the path of a loop. And a loop can live inside a loop.

## break and continue

<p class="exam-line"><strong>Exam:</strong> "Which numbers are printed?"</p>

![2 is skipped by continue, and break leaves at 4](../assets/loops/stop-and-skip.png){ .lab-diagram width="640" }

- `continue` = skip the rest of **this round**.
- `break` = leave **the loop** now.

```cpp
for (int i = 1; i <= 5; i++) {
    if (i == 2) continue;
    if (i == 4) break;
    cout << i << " ";
}
```

| i | What happens | Prints |
| --- | --- | --- |
| 1 | nothing special | `1` |
| 2 | `continue` | |
| 3 | nothing special | `3` |
| 4 | `break` | |

It prints `1 3`. The number 5 never comes.

--8<-- "_bank/lab-04-break-continue-loops.md"

--8<-- "_bank/loops-stop-1.md"

## A loop inside a loop

<p class="exam-line"><strong>Exam:</strong> "What shape does it print?" or "How many times does it run?"</p>

This is called a **nested loop**. Nested means one inside the other.

![For each row, col goes 1, 2, 3](../assets/loops/nested-grid.png){ .lab-diagram width="640" }

```cpp
for (int row = 1; row <= 2; row++) {
    for (int col = 1; col <= 3; col++) {
        cout << row * col << " ";
    }
    cout << endl;
}
```

| row | col | Prints |
| --- | --- | --- |
| 1 | 1, 2, 3 | `1 2 3` |
| 2 | 1, 2, 3 | `2 4 6` |

The inner loop **starts again** for every row. Think of a clock: the small steps finish before the big step moves.

!!! tip "Count the rounds"
    2 rows x 3 columns = 6 rounds of the inner body.

--8<-- "_bank/lab-05-nested-loops.md"

--8<-- "_bank/loops-nested-1.md"

## Which loop, and how does it stop?

<p class="exam-line"><strong>Exam:</strong> "Which loop is best here?"</p>

| You know | Best loop |
| --- | --- |
| how many rounds | `for` |
| maybe zero rounds | `while` |
| at least one round | `do-while` |

A loop can stop in different ways. Your slides give each way a name:

| Code | Stops when | Name in the slides |
| --- | --- | --- |
| `while (i <= 5)` | the count is done | counter |
| `while (x != -1)` | the user types -1 | sentinel |
| `while (!found)` | a yes/no box changes | flag |
| `while (cin >> x)` | there is no more input | EOF |
| `for (;;)` | never, without `break` | infinite |

--8<-- "_bank/loops-sentinel-1.md"

--8<-- "_bank/loops-flag-1.md"

## Next step

Go to [Traps and Quiz](quiz.md).
