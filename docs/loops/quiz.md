# Traps and Quiz

## Bug hunt: The Sneaky Semicolon

<p class="exam-line"><strong>Exam:</strong> "What does it print?" with one extra <code>;</code> that is easy to miss.</p>

![A semicolon after for makes an empty body](../assets/loops/sneaky-semicolon.png){ .lab-diagram width="640" }

This small loop has the same trap:

```cpp
int i;
for (i = 1; i <= 2; i++);
cout << i;
```

| i | i <= 2 ? | Body |
| --- | --- | --- |
| 1 | true | empty |
| 2 | true | empty |
| 3 | false | stop |

It prints only `3`. Now find the same trap in a file:

--8<-- "_bank/lab-06-bug-sum-loops.md"

## Trap table

Read this before the quiz.

| Trap | What to check |
| --- | --- |
| **The Sneaky Semicolon** `for (...);` | The body is empty. The next part runs one time. |
| **One Too Many** `<` or `<=` | Test the last number by hand. |
| **The Frozen Loop** | Does something change the test? If not, it never stops. |
| **The Skipped Step** | In a `while`, `continue` can skip `i++`. |
| **The Late Test** | `do-while` always runs one time. |
| **The Lost Name** | `for (int i...)`: `i` does not exist after the loop. |
| **The Old Value** `x--` | It tests the old value, then changes `x`. |

## Quiz

10 questions. Take 25 minutes. Use a trace table.

--8<-- "_bank/quiz-loops.md"

## My score

- **8 to 10:** Great. Go on.
- **5 to 7:** Read the trap table. Do the wrong questions again tomorrow.
- **0 to 4:** Do the lab files again, with the debugger.
