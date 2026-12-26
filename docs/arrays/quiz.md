# Traps and Quiz

## Bug hunt: One Box Too Far

<p class="exam-line"><strong>Exam:</strong> Look at the last number of the loop. Is there a box for it?</p>

![Box 4 is outside an array of 4 boxes](../assets/arrays/too-far.png){ .lab-diagram width="640" }

C++ does not stop you. It reads what is there, and the answer can be anything.

--8<-- "_bank/lab-06-bug-range-arrays.md"

## Trap table

Read this before the quiz.

| Trap | What to check |
| --- | --- |
| **One Box Too Far** | `a[4]` does not exist in `int a[4]`. |
| **Count From Zero** | `a[2]` is the **third** box. |
| **The Quiet Zero** | `int a[5] = {1};` puts 0 in the rest. |
| **The Shared Row** | A function changes the real array. |
| **Place or Value** | `i` is the place. `a[i]` is the value. |
| **The Hidden End** `\0` | It needs one more box. |
| **Row First** | `m[row][col]`, never the other way. |

## Quiz

10 questions. Take 25 minutes. Draw the boxes.

--8<-- "_bank/quiz-arrays.md"

## My score

- **8 to 10:** Great. Go on.
- **5 to 7:** Read the trap table. Do the wrong questions again tomorrow.
- **0 to 4:** Do the lab files again, with the debugger.
