# Names and Defaults

Two boxes can have the same name. Two functions can too.

## Which x is it?

<p class="exam-line"><strong>Exam:</strong> The same name is used in two places. You say which one changes.</p>

![grow uses the x of the file, main has its own x](../assets/functions/scope-boxes.png){ .lab-diagram width="640" }

- Look **inside** the function first. Is there an `int x` there? Use it.
- If not, use the `x` at the **top of the file**.
- `::x` always means the `x` at the top.

```cpp
int x = 10;
void grow() { x = x + 5; }
int main() {
    int x = 1;
    grow();
    cout << x << " " << ::x;
}
```

| Step | x at the top | x in main |
| --- | --- | --- |
| Start | 10 | 1 |
| `grow()` | **15** | 1 |

It prints `1 15`. Books call the top one **global** and the inside one **local**.

!!! tip "static"
    A normal box is new in every call. A `static` box is made one time and **remembers** its value.

--8<-- "_bank/functions-scope-1.md"

--8<-- "_bank/lab-04-scope-functions.md"

!!! tip "Extra { } inside a function"
    An `int x` inside `{ }` is a new box. It is gone after the `}`. With no `int`, you use the box outside.

--8<-- "_bank/functions-block-1.md"

## Default values

<p class="exam-line"><strong>Exam:</strong> A call has fewer inputs than the function.</p>

![Missing inputs get the default values 3 and 1](../assets/functions/default-fill.png){ .lab-diagram width="640" }

```cpp
int f(int a, int b = 3, int c = 1) {
    return a * b + c;
}
```

| Call | a | b | c | Comes back |
| --- | --- | --- | --- | --- |
| `f(2)` | 2 | 3 | 1 | 7 |
| `f(2, 5)` | 2 | 5 | 1 | 11 |
| `f(2, 5, 4)` | 2 | 5 | 4 | 14 |

Inputs fill from the **left**. Default values stay on the **right**.

--8<-- "_bank/functions-default-1.md"

## Same name, different inputs

<p class="exam-line"><strong>Exam:</strong> "Which function runs?"</p>

This is called **overloading**. C++ looks at the **type** and the **number** of inputs.

| Call | Input type | Runs |
| --- | --- | --- |
| `show(7)` | `int` | `show(int n)` |
| `show('7')` | `char` | `show(char n)` |
| `show(7.0)` | `double` | `show(double n)` |

A different return type alone is **not** enough. It does not compile.

--8<-- "_bank/lab-05-default-functions.md"

## Words and ready functions

<p class="exam-line"><strong>Exam:</strong> The question may use these words from your slides.</p>

For `int add(int a, int b)` and the call `add(2, 3)`:

| Word | Means | Here |
| --- | --- | --- |
| Formal parameter | the name in the function | `a` and `b` |
| Actual parameter | the value you send | `2` and `3` |
| Prototype | the first line, with `;`, above `main` | `int add(int, int);` |

You need a prototype when the function is written **below** `main`.

Some functions are ready. Add `#include <cmath>`. They give a `double`.

| Code | Value | Means |
| --- | --- | --- |
| `pow(2, 3)` | 8 | 2 x 2 x 2 |
| `sqrt(16)` | 4 | square root |
| `floor(2.7)` | 2 | go down |
| `ceil(2.1)` | 3 | go up |
| `floor(-2.1)` | -3 | down, so -3 |

--8<-- "_bank/functions-math-1.md"

--8<-- "_bank/functions-prototype-1.md"

## Next step

Go to [Traps and Quiz](quiz.md).
