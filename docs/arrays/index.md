# Boxes in a Row

An **array** is a row of boxes with one name. All boxes have the same type.

![An array with 5 boxes, 2 values given, the rest is 0](../assets/arrays/row-of-boxes.png){ .lab-diagram width="640" }

## The box number

<p class="exam-line"><strong>Exam:</strong> "What is in <code>a[2]</code>?" Remember: count from 0.</p>

The number of a box is its **index**. 5 boxes have the numbers 0 to **4**.

```cpp
int a[4] = {3, 6};
a[2] = a[0] + a[1];
a[0] = a[2] * 2;
cout << a[0] << " " << a[2] << " " << a[3];
```

| Step | a[0] | a[1] | a[2] | a[3] |
| --- | --- | --- | --- | --- |
| Start | 3 | 6 | 0 | 0 |
| `a[2] = ...` | 3 | 6 | **9** | 0 |
| `a[0] = ...` | **18** | 6 | 9 | 0 |

It prints `18 9 0`.

!!! warning "No values at all?"
    `int a[4];` inside a function has **unknown** values, not 0.

--8<-- "_bank/lab-01-index-arrays.md"

--8<-- "_bank/arrays-index-1.md"

--8<-- "_bank/arrays-fill-1.md"

## An array goes to a function

<p class="exam-line"><strong>Exam:</strong> There is no <code>&amp;</code>. Does the array change? Yes!</p>

![a and b are the same boxes, there is no copy](../assets/arrays/same-array.png){ .lab-diagram width="640" }

```cpp
void f(int b[]) {
    b[0] = 9;
}
int main() {
    int a[3] = {1, 2, 3};
    f(a);
    cout << a[0];
}
```

| Step | a[0] | b[0] |
| --- | --- | --- |
| Start | 1 | |
| `f(a)` | 1 | 1, the same box |
| `b[0] = 9` | **9** | **9** |

It prints `9`. A normal `int` is copied. An array is **not**.

--8<-- "_bank/lab-02-to-function-arrays.md"

--8<-- "_bank/arrays-fun-1.md"

## Bubble sort

<p class="exam-line"><strong>Exam:</strong> "What is the array after the first round?"</p>

Look at two neighbors. Is the left one bigger? They change places. Then go one step right.

![After round 1 the 8 is last, after round 3 all is sorted](../assets/arrays/sort-rounds.png){ .lab-diagram width="640" }

Round 1, step by step:

| Look at | Bigger on the left? | Array after |
| --- | --- | --- |
| 5, 2 | yes, change | `2 5 8 1` |
| 5, 8 | no | `2 5 8 1` |
| 8, 1 | yes, change | `2 5 1 8` |

After each round, one more number is in its last place.

--8<-- "_bank/lab-05-sort-arrays.md"

## Next step

Go to [Text and Grids](text-grids.md).
