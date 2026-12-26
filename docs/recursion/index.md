# Recursion

**Recursion** means a function calls itself. It needs two parts:

![The stop, and the smaller call](../assets/recursion/two-parts.png){ .lab-diagram width="640" }

Books call the stop the **base case**. Find it first, always.

## Before or after the call?

<p class="exam-line"><strong>Exam:</strong> "What does it print?" The place of <code>cout</code> decides the order.</p>

![Print first gives 3 2 1, call first gives 1 2 3](../assets/recursion/print-place.png){ .lab-diagram width="640" }

```cpp
void f(int n) {
    if (n == 0) return;
    f(n - 1);
    cout << n << " ";
}
```

Trace `f(3)`. Go down, then come back up:

| Step | Call | What happens | Prints |
| --- | --- | --- | --- |
| 1 | `f(3)` | waits for `f(2)` | |
| 2 | `f(2)` | waits for `f(1)` | |
| 3 | `f(1)` | waits for `f(0)` | |
| 4 | `f(0)` | stops | |
| 5 | `f(1)` | goes on | `1` |
| 6 | `f(2)` | goes on | `2` |
| 7 | `f(3)` | goes on | `3` |

Each call has its **own** `n`. The last call finishes first.

--8<-- "_bank/lab-01-countdown-recursion.md"

--8<-- "_bank/recursion-before-1.md"

--8<-- "_bank/lab-02-print-after-recursion.md"

--8<-- "_bank/recursion-after-1.md"

## An answer comes back

<p class="exam-line"><strong>Exam:</strong> "What does <code>fact(4)</code> give?"</p>

![fact(3) goes down to fact(1), then 1, 2 and 6 come back](../assets/recursion/down-and-back.png){ .lab-diagram width="640" }

```cpp
int fact(int n) {
    if (n <= 1) return 1;
    return n * fact(n - 1);
}
```

| Call | Work | Comes back |
| --- | --- | --- |
| `fact(1)` | stop | 1 |
| `fact(2)` | 2 x 1 | 2 |
| `fact(3)` | 3 x 2 | 6 |

!!! tip "Start from the stop"
    Write the smallest call first. Then go up, one line for each call.

--8<-- "_bank/recursion-return-1.md"

--8<-- "_bank/lab-03-factorial-recursion.md"

--8<-- "_bank/recursion-change-1.md"

--8<-- "_bank/recursion-type-1.md"

## Digits

<p class="exam-line"><strong>Exam:</strong> <code>% 10</code> and <code>/ 10</code> together mean "work on the digits".</p>

| n | n % 10 | n / 10 |
| --- | --- | --- |
| 358 | 8 | 35 |
| 35 | 5 | 3 |
| 3 | 3 | 0 |

--8<-- "_bank/lab-04-digits-recursion.md"

--8<-- "_bank/recursion-digits-1.md"

## Next step

Go to [Traps and Quiz](quiz.md).
