# Traps and Quiz

## Bug hunt: The Lost Copy

<p class="exam-line"><strong>Exam:</strong> The function changes a number. But does <code>main</code> see it?</p>

No `&` means a copy. The copy is gone when the function ends.

--8<-- "_bank/lab-06-bug-bonus-functions.md"

## Trap table

Read this before the quiz.

| Trap | What to check |
| --- | --- |
| **The Lost Copy** | No `&`? Then `main` does not change. |
| **The Cut Number** | An `int` function cuts 2.5 to 2. |
| **The Early Exit** | `return` ends the function now. |
| **The Twin Name** | Is there a new `int x` inside? Then it is another box. |
| **The Memory Box** `static` | It keeps its value for the next call. |
| **The Left Hole** | `int f(int a = 1, int b)` does not compile. |
| **Inside First** | In `f(g(3))`, `g` runs first. |

!!! warning "A strange one: `x + fun(++x)`"
    C++ does not say which side goes first. Two computers can print two answers. Do not write code like this.

    In your slides, `fun` stops and gives back `x` when `x > 4`. There, `++x` goes first. So `fun(1)` is 2 + 3 + 4 + 5 + 5 = **19**. With `x + fun(x + 1)` it is always 15.

## Quiz

10 questions. Take 25 minutes. Draw the boxes for each call.

--8<-- "_bank/quiz-functions.md"

## My score

- **8 to 10:** Great. Go on.
- **5 to 7:** Read the trap table. Do the wrong questions again tomorrow.
- **0 to 4:** Do the lab files again, with the debugger.
