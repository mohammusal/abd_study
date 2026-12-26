# Traps and Quiz

## Bug hunt: The Missing Stop

<p class="exam-line"><strong>Exam:</strong> "What happens when it runs?" Check if it can stop.</p>

![The calls pass 0 and go on until the crash](../assets/recursion/no-stop.png){ .lab-diagram width="640" }

Each call uses some memory. With no stop, the memory gets full and the program crashes.

--8<-- "_bank/lab-05-bug-no-stop-recursion.md"

## Trap table

Read this before the quiz.

| Trap | What to check |
| --- | --- |
| **The Missing Stop** | Is there an `if` with a `return`? |
| **The Jump Over** | `n - 2` can jump over 0. Try an odd number. |
| **The Same Call** | `f(n)` inside `f(n)` never gets smaller. |
| **The Late Print** | `cout` after the call prints the small number first. |
| **The Stop Value** | Does the last call give 0, 1 or `n`? |
| **The Double Print** | `cout` before **and** after: down, then back up. |

## Quiz

10 questions. Take 25 minutes. Write one line for each call.

--8<-- "_bank/quiz-recursion.md"

## My score

- **8 to 10:** Great. Go on.
- **5 to 7:** Read the trap table. Do the wrong questions again tomorrow.
- **0 to 4:** Do the lab files again, with the debugger.
