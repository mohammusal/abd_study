# Traps and Quiz

## Bug hunt: The Empty Pointer

<p class="exam-line"><strong>Exam:</strong> Before <code>*p</code>, ask: does <code>p</code> point to a real box?</p>

![nullptr means no box, so the program crashes](../assets/pointers/empty.png){ .lab-diagram width="640" }

`nullptr` means "points to nothing". Old code writes `NULL` or `0`.

--8<-- "_bank/lab-05-bug-empty-pointers.md"

## Trap table

Read this before the quiz.

| Trap | What to check |
| --- | --- |
| **The Empty Pointer** | Give `p` an address before `*p`. |
| **Box or Arrow** | `*p = 3` changes a box. `p = &y` moves the arrow. |
| **The Brackets** | `*(p + 1)` moves first. `*p + 1` adds 1. |
| **The Two Stars** | `int *p` makes a pointer. `*p = 5` opens the box. |
| **The Late Step** | `*p++` gives the old box, then moves. |
| **The Twin Arrows** | Two pointers, one box. One change, both see it. |
| **The Gone Box** | Do not use `*p` after `delete p`. |

## Quiz

10 questions. Take 25 minutes. Draw an arrow for each pointer.

--8<-- "_bank/quiz-pointers.md"

## My score

- **8 to 10:** Great. Go on.
- **5 to 7:** Read the trap table. Do the wrong questions again tomorrow.
- **0 to 4:** Do the lab files again, with the debugger.
