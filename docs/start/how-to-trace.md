# How to Trace

**Trace** means: be the computer. Go line by line and write what changes.

<p class="exam-line"><strong>Exam:</strong> "What does this code print?"</p>

## 1. Draw a box for each variable

![Each line changes the boxes for a and b](../assets/start/boxes.png){ .lab-diagram width="640" }

A **variable** is a box with a name. It keeps one value.

When the value changes, **cross out** the old one. Write the new one.

## 2. Write one row for each step

```cpp linenums="1"
int a = 5;
int b = a++;
a = a + b;
cout << a << " " << b;
```

| Line | a | b | Prints |
| --- | --- | --- | --- |
| 1 | 5 | | |
| 2 | 6 | 5 | |
| 3 | 11 | 5 | |
| 4 | 11 | 5 | `11 5` |

!!! tip "The 4 rules"
    1. One line at a time. Never jump.
    2. Do the right side of `=` first.
    3. Write the output in its own column.
    4. Copy spaces and new lines too.

**Your turn.** Trace this on paper. Then open the answer.

```cpp linenums="1"
int x = 3;
int y = x + 2;
x = y * 2;
y--;
cout << x << y;
```

??? success "Show the trace"
    | Line | x | y | Prints |
    | --- | --- | --- | --- |
    | 1 | 3 | | |
    | 2 | 3 | 5 | |
    | 3 | 10 | 5 | |
    | 4 | 10 | 4 | |
    | 5 | 10 | 4 | `104` |

    There is no space in the `cout` line. So 10 and 4 join and look like 104.

## 3. Find the data type

<p class="exam-line"><strong>Exam:</strong> "What is the data type of this?"</p>

A **data type** says what kind of value it is.

![An int and a double give a double](../assets/start/type-steps.png){ .lab-diagram width="640" }

Look at **both sides**. The bigger type wins.

| You see | Type | Why |
| --- | --- | --- |
| `5 / 2` | `int` | both sides are `int` |
| `5 / 2.0` | `double` | one side is `double` |
| `'A'` | `char` | single quotes, one letter |
| `'A' + 1` | `int` | a letter becomes a number in math |
| `"A"` | text | double quotes |
| `x > 3` | `bool` | a test: true or false |

## 4. Find a bug

A **bug** is a mistake in the code.

<p class="exam-line"><strong>Exam:</strong> "Which line has the error?"</p>

Ask these questions in order:

1. Is a `;` missing? Is there one too many?
2. Does every name exist on this line?
3. Is it `=` or `==`?
4. Does the first round work? Does the last round work?

## Next step

Print the [trace sheet](trace-sheet.md). Then start [Loops](../loops/index.md).
