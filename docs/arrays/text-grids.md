# Text and Grids

An array can hold letters. It can also have rows and columns.

## Text in an array

<p class="exam-line"><strong>Exam:</strong> "How many letters?" and "How many boxes?" are two different questions.</p>

![Hello has 5 letters and one end mark](../assets/arrays/text-end.png){ .lab-diagram width="640" }

The mark `\0` says "the text ends here". You do not see it, but it needs a box.

```cpp
char s[] = "cat";
s[0] = 'h';
cout << s << " " << sizeof(s);
```

| Step | s[0] | s[1] | s[2] | s[3] |
| --- | --- | --- | --- | --- |
| Start | `c` | `a` | `t` | `\0` |
| `s[0] = 'h'` | **`h`** | `a` | `t` | `\0` |

It prints `hat 4`.

| Code | Means | For "cat" |
| --- | --- | --- |
| `strlen(s)` | number of letters | 3 |
| `sizeof(s)` | number of boxes | 4 |

--8<-- "_bank/arrays-type-1.md"

--8<-- "_bank/lab-03-text-arrays.md"

--8<-- "_bank/arrays-text-1.md"

## Rows and columns

<p class="exam-line"><strong>Exam:</strong> "What is <code>m[1][2]</code>?" The row is always first.</p>

![m[1][2] is row 1, column 2](../assets/arrays/grid.png){ .lab-diagram width="640" }

This is a **2D array**. You need a loop inside a loop to visit every box.

```cpp
int m[2][3] = {{1, 2, 3}, {4, 5, 6}};
for (int c = 0; c < 3; c++) {
    cout << m[0][c] + m[1][c] << " ";
}
```

| c | m[0][c] | m[1][c] | Prints |
| --- | --- | --- | --- |
| 0 | 1 | 4 | `5` |
| 1 | 2 | 5 | `7` |
| 2 | 3 | 6 | `9` |

It adds each **column**.

--8<-- "_bank/arrays-grid-1.md"

--8<-- "_bank/lab-04-grid-arrays.md"

## Small rules for arrays

<p class="exam-line"><strong>Exam:</strong> "Which line is wrong?"</p>

| Code | What happens |
| --- | --- |
| `b = a;` | Does not compile. Copy box by box, with a loop. |
| `int a[] = {5, 6, 7};` | C++ counts for you: 3 boxes. |
| `void f(const int a[])` | `f` can read the array, but not change it. |
| `void f(int m[][3])` | A grid needs its number of columns. |

**Search** means: look at box 0, then 1, then 2. Stop when you find it.

--8<-- "_bank/arrays-copy-1.md"

--8<-- "_bank/arrays-search-1.md"

## Next step

Go to [Traps and Quiz](quiz.md).
