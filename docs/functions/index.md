# Call, Copy or Original

A **function** is a small machine. Inputs go in. One answer can come back.

## Call and return

<p class="exam-line"><strong>Exam:</strong> One function calls another. You find the last number.</p>

![2 and 3 go into add, and 5 comes back to main](../assets/functions/call-path.png){ .lab-diagram width="640" }

```cpp
int add(int a, int b) {
    return a + b;
}
int main() {
    int x = add(2, 3);
    cout << add(x, 1);
}
```

| Call | a | b | Comes back |
| --- | --- | --- | --- |
| `add(2, 3)` | 2 | 3 | 5 |
| `add(5, 1)` | 5 | 1 | 6 |

It prints `6`. Three rules:

- The word before the name is the **type that comes back**.
- `void` means **nothing** comes back.
- `return` **ends** the function. The lines after it do not run.

--8<-- "_bank/lab-01-call-functions.md"

--8<-- "_bank/functions-call-1.md"

--8<-- "_bank/functions-type-1.md"

## Copy or original?

<p class="exam-line"><strong>Exam:</strong> Almost sure to come. Look for the <code>&amp;</code> sign first.</p>

![int n makes a copy, int &n uses the same box](../assets/functions/copy-or-same.png){ .lab-diagram width="640" }

```cpp
void fun(int a, int &b) {
    a++;
    b++;
}
int main() {
    int x = 1, y = 1;
    fun(x, y);
    cout << x << " " << y;
}
```

| Step | x | y | a | b |
| --- | --- | --- | --- | --- |
| Start | 1 | 1 | | |
| `fun(x, y)` | 1 | 1 | 1 (copy) | same box as `y` |
| `a++` | 1 | 1 | 2 | |
| `b++` | 1 | **2** | 2 | |

It prints `1 2`. Books call these **by value** (copy) and **by reference** (`&`).

--8<-- "_bank/lab-02-copy-functions.md"

--8<-- "_bank/functions-copy-1.md"

--8<-- "_bank/lab-03-reference-functions.md"

--8<-- "_bank/functions-ref-1.md"

## Next step

Use your functions: [build a shop bill](build.md).
