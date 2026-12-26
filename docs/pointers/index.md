# Pointers

Every box has an **address**, like a house. A **pointer** is a box that keeps an address.

![p keeps the address of x, and *p is x itself](../assets/pointers/address.png){ .lab-diagram width="640" }

## Two signs: & and *

<p class="exam-line"><strong>Exam:</strong> The code changes <code>*p</code>. You say what <code>x</code> is now.</p>

| Code | Say it like this |
| --- | --- |
| `int *p;` | `p` is a pointer to an `int` |
| `p = &x;` | `p` gets the **address** of `x` |
| `*p = 7;` | open the box at that address, put 7 in |

```cpp
int x = 5, y = 1;
int *p = &x;
*p = 7;
p = &y;
*p = *p + x;
cout << x << " " << y;
```

| Step | p points to | x | y |
| --- | --- | --- | --- |
| `int *p = &x;` | `x` | 5 | 1 |
| `*p = 7;` | `x` | **7** | 1 |
| `p = &y;` | `y` | 7 | 1 |
| `*p = *p + x;` | `y` | 7 | **8** |

It prints `7 8`. With a `*`, a **box** changes. Without it, the **arrow** moves.

--8<-- "_bank/lab-01-address-pointers.md"

--8<-- "_bank/pointers-value-1.md"

--8<-- "_bank/pointers-two-1.md"

--8<-- "_bank/pointers-type-1.md"

## A pointer and an array

<p class="exam-line"><strong>Exam:</strong> <code>*(p + 1)</code> or <code>*p + 1</code>? They are not the same.</p>

![p, p + 1 and p + 2 point to boxes 0, 1 and 2](../assets/pointers/walk.png){ .lab-diagram width="640" }

The name of an array is the address of box 0. So `int *p = a;` needs no `&`.

For `int a[4] = {10, 20, 30, 40};` and `p = a`:

| Code | What it does | Value |
| --- | --- | --- |
| `*p` | open box 0 | 10 |
| `*(p + 1)` | move one box, then open | 20 |
| `*p + 1` | open box 0, then add 1 | 11 |
| `p[2]` | the same as `a[2]` | 30 |

--8<-- "_bank/lab-02-array-pointers.md"

--8<-- "_bank/pointers-array-1.md"

## A pointer in a function

<p class="exam-line"><strong>Exam:</strong> The call has <code>&amp;x</code>. So <code>x</code> can change.</p>

| Function | Call | Can x change? |
| --- | --- | --- |
| `f(int n)` | `f(x)` | no, a copy |
| `f(int &n)` | `f(x)` | yes |
| `f(int *p)` | `f(&x)` | yes, with `*p` |

--8<-- "_bank/lab-03-parameter-pointers.md"

--8<-- "_bank/pointers-change-1.md"

## new and delete

<p class="exam-line"><strong>Exam:</strong> <code>new</code> goes with <code>delete</code>. <code>new[]</code> goes with <code>delete[]</code>.</p>

![new makes a box, delete gives it back](../assets/pointers/new-delete.png){ .lab-diagram width="640" }

After `delete p;` do not use `*p`. The box is gone.

--8<-- "_bank/lab-04-new-delete-pointers.md"

--8<-- "_bank/pointers-new-1.md"

## Small rules for pointers

<p class="exam-line"><strong>Exam:</strong> "What is the type of <code>q</code>?"</p>

| Code | What it means |
| --- | --- |
| `int *p, q;` | Only `p` is a pointer. `q` is a normal `int`. |
| `p == q` | Is it the same **box**? |
| `*p == *q` | Is it the same **value**? |
| `p + 1` | One box, not one byte. An `int` has 4 bytes, a `double` has 8. |

`new` without `delete` is a **memory leak**: the box is lost, but still used up.

--8<-- "_bank/pointers-names-1.md"

--8<-- "_bank/pointers-compare-1.md"

## Next step

Go to [Traps and Quiz](quiz.md).
