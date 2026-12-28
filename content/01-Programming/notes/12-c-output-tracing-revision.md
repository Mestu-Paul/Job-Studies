# 12. Output Tracing and Final Revision (C)

This note has three parts. The **method** for answering "what is the output?" questions, **worked examples** traced step by step, and a **final revision** list of every C trap from notes 01–11. Every output below was checked by compiling and running the code.

## The method

### What happens

"Find the output" questions are not about remembering; they're about **tracing**: running the program by hand, one line at a time, exactly as the computer would. Errors come from skipping a step in your head. So write it down:

1. **Make a table** with one column per variable. Each time a variable changes, write its new value in a new row. For a loop, one row per iteration.
2. **Read each line literally**, not by what it seems to mean. `if (x = 0)` is an assignment. `for (...);` has an empty body. Indentation means nothing to C.
3. **Watch the types.** int / int drops the fraction. `%` takes the sign of the left operand. `char` arithmetic uses ASCII codes.
4. **Watch when `++` happens.** Postfix uses the old value; prefix uses the new value.
5. **Watch control flow.** Does the `switch` have `break`s? Does `continue` skip an update? Does `&&` or `||` skip its right side?
6. **For functions:** call by value doesn't change the caller; a `static` local keeps its value; a print before the recursive call comes out in order, a print after comes out reversed.
7. **Check for undefined behaviour.** If the code changes the same variable twice in one expression (`i++ + i++`), reads an array out of bounds, or uses an uninitialised variable, the answer is "undefined" or "garbage", not a number.

### Key points

- Trace on paper with a variable table; never trace in your head.
- Read literally: `=` vs `==`, stray `;`, missing `break`, missing braces.
- Types decide results: integer division, `%` sign, char codes.
- Undefined behaviour has no single correct output.

## Worked examples

### Example 1: loop with continue

```c
int i, s = 0;
for (i = 1; i <= 5; i++) {
    if (i == 3) continue;
    s += i;
}
printf("%d %d", s, i);
```

| i | i == 3? | s |
|---|---|---|
| 1 | no | 1 |
| 2 | no | 3 |
| 3 | yes, skip | 3 |
| 4 | no | 7 |
| 5 | no | 12 |
| 6 | loop ends | |

`continue` skipped only the `s += i` for i = 3; the `i++` still ran. After the loop, `i` is 6, the first value that fails `i <= 5`. **Output: `12 6`**.

### Example 2: integer division and `%`

```c
int a = 10, b = 3;
float c = a / b;
printf("%.2f %d %d", c, a % b, -a % b);
```

`a / b` is int / int = 3, and only then stored in the float: 3.00. `10 % 3` is 1. `-10 % 3`: the sign follows the left operand, so −1. **Output: `3.00 1 -1`**.

### Example 3: switch fall-through

```c
int x = 2;
switch (x) {
    case 1: x += 1;
    case 2: x += 2;
    case 3: x += 3; break;
    default: x = 0;
}
printf("%d", x);
```

The switch is decided once, at the start, by x = 2, and jumps to `case 2`: x becomes 4. There's no `break`, so it falls into `case 3`: x becomes 7. Then `break`. The fact that x changed doesn't make it jump again. **Output: `7`**.

### Example 4: static local variable

```c
int f(int n) {
    static int s = 0;
    s += n;
    return s;
}

printf("%d ", f(1));
printf("%d ", f(2));
printf("%d",  f(3));
```

`s` is created once and keeps its value. First call: s = 0 + 1 = 1. Second: 1 + 2 = 3. Third: 3 + 3 = 6. **Output: `1 3 6`**.

(If all three calls were written in **one** `printf`, as `printf("%d %d %d", f(1), f(2), f(3))`, the answer would depend on the compiler. C does **not** fix the order in which a function's arguments are evaluated, so a compiler may call `f(3)` first. Our compiler gave `1 3 6`, but `6 5 3` would also be legal.)

### Example 5: recursion with prints on both sides

```c
void r(int n) {
    if (n <= 0) return;
    printf("%d ", n);
    r(n - 2);
    printf("%d ", n);
}

r(5);
```

`r(5)` prints 5, calls `r(3)`. `r(3)` prints 3, calls `r(1)`. `r(1)` prints 1, calls `r(-1)`, which returns at once. Now the calls finish in reverse: `r(1)` prints 1, `r(3)` prints 3, `r(5)` prints 5. **Output: `5 3 1 1 3 5`**.

### Example 6: string and character arithmetic

```c
char s[] = "BANK";
int i;
for (i = 0; s[i] != '\0'; i++)
    s[i] = s[i] + 1;
printf("%s %d", s, i);
```

Each letter's code goes up by 1: B to C, A to B, N to O, K to L. The loop stops at the `'\0'`, with i = 4 (the length). **Output: `CBOL 4`**.

### Example 7: reversing a number

```c
int n = 1234, rev = 0;
while (n > 0) {
    rev = rev * 10 + n % 10;
    n /= 10;
}
printf("%d", rev);
```

| n | n % 10 | rev |
|---|---|---|
| 1234 | 4 | 4 |
| 123 | 3 | 43 |
| 12 | 2 | 432 |
| 1 | 1 | 4321 |
| 0 | stop | |

**Output: `4321`**. Replace the line with `sum += n % 10` and the same loop gives the sum of digits, 10.

### Example 8: counting loop runs

```c
int i = 0, c = 0;
while (i < 10) { i += 3; c++; }
printf("%d %d", i, c);
```

i goes 3, 6, 9, 12. At 9 the check `9 < 10` is still true, so one more run makes it 12. **Output: `12 4`**.

### Example 9: swap without a temporary variable

```c
int x = 5, y = 10;
x = x + y;     // x = 15
y = x - y;     // y = 15 - 10 = 5
x = x - y;     // x = 15 - 5 = 10
printf("%d %d", x, y);
```

**Output: `10 5`**.

### Example 10: assignment inside if

```c
int a = 1, b = 0;
if (a = b) printf("yes");
else       printf("no %d", a);
```

`a = b` stores 0 in `a`; the condition is 0, so false. **Output: `no 0`**.

### Example 11: block scope

```c
int x = 10;
{ int x = 20; x++; }
printf("%d", x);
```

The inner `x` is a different variable that hides the outer one only inside the braces. **Output: `10`**.

### Example 12: pattern printing

```c
for (i = 1; i <= 3; i++) {
    for (j = 1; j <= i; j++) printf("*");
    printf("\n");
}
```

Row i prints i stars. **Output:**
```
*
**
***
```

## Answers that are "undefined" or "compiler-dependent"

Some code has no single correct output. Recognise it:

- Changing a variable twice in one expression, or changing it and reading it elsewhere in the same expression: `i = i++`, `i++ + ++i`, `a[i] = i++`, `printf("%d %d", i++, i++)`. **Undefined**.
- The order of evaluating function arguments: `printf("%d %d", f(), g())` where both change shared data. **Unspecified** (compiler-dependent).
- Using an uninitialised local variable. **Garbage**.
- Reading or writing outside an array. **Undefined**.
- Signed integer overflow. **Undefined** (in practice it wraps).
- Dereferencing NULL or a freed pointer. **Undefined** (usually a crash).
- Modifying a string literal through a `char *`. **Undefined** (usually a crash).
- `sizeof(int)`, `sizeof(long)`, whether `char` is signed: **implementation-defined**. Assume `int` = 4 bytes unless the question says a 16-bit compiler.

## Final revision: every C trap

| Topic | Trap | Answer |
|---|---|---|
| Build | missing `main` | linker error |
| Types | `sizeof(char)` | always 1 |
| Types | `unsigned char` 255 + 1 | 0 |
| Literals | `010`, `0x10` | 8, 16 |
| Literals | `sizeof('A')` in C | 4 |
| printf | `printf("%d", printf("Hi"))` | `Hi2` |
| scanf | reading a double | `%lf` |
| Conversion | `float f = 7 / 2;` | 3.0 |
| Conversion | `-1 < 1u` | false |
| Conversion | `float x = 0.1; x == 0.1` | false |
| Operators | `-7 % 3` | −1 |
| Operators | `3 > 2 > 1` | 0 |
| Operators | `a && b++` with a = 0 | b unchanged |
| Operators | `~5` | −6 |
| Operators | `x = 1, 2, 3` | x = 1 |
| Operators | `sizeof(k++)` | k unchanged |
| Operators | `x & 1 == 0` | `x & (1 == 0)` |
| Control | `if (x = 0)` | false, x = 0 |
| Control | dangling else | nearest unmatched `if` |
| Control | `switch` without `break` | falls through |
| Control | `switch` on float | compile error |
| Control | `do-while` minimum runs | 1 |
| Control | `for (...);` | empty body |
| Functions | `swap(int a, int b)` | caller unchanged |
| Functions | static local | initialised once, keeps value |
| Functions | `register int x; &x` | error |
| Recursion | no base case | stack overflow |
| Arrays | `int a[5] = {1, 2};` | 1 2 0 0 0 |
| Arrays | `sizeof` of an array parameter | pointer size |
| Arrays | 2-D storage in C | row-major |
| Strings | `char s[] = "Bank"` | sizeof 5, strlen 4 |
| Strings | `s == "Bank"` | compares addresses |
| Pointers | `int *p` + 1 | + 4 bytes |
| Pointers | `*p++` vs `(*p)++` | move pointer vs add to value |
| Pointers | `int *p, q;` | q is an int |
| Pointers | pointer + pointer | error |
| struct | `s1 == s2` | error |
| struct | `{char; int; char}` | 12 bytes |
| union | size | largest member |
| enum | `{A, B = 5, C}` | 0, 5, 6 |
| Memory | `malloc` / `calloc` content | garbage / zero |
| Files | `"w"` on an existing file | erases it |
| Macros | `#define SQ(x) x*x`, `SQ(2+3)` | 11 |
| main | `./prog a b`: argc | 3 |

## Self-check (without looking)

- [ ] Trace: `int i = 5; while (i --> 0) printf("%d", i);` (read `i --> 0` as `(i--) > 0`).
- [ ] Trace: `int a = 5, b = 2; printf("%d %d %.1f", a / b, a % b, (float)a / b);`
- [ ] Trace: `for (i = 0; i < 3; i++) for (j = i; j < 3; j++) c++;` What is c?
- [ ] Which of these have no single correct output: `i = i++`, `a[i] = i`, `x = y++ + y`?
- [ ] Without looking, list ten traps from the table above.

## Practice

- [ ] MCQ: [set 4](../mcq-04.md) questions 11–35 (mixed output tracing)
- [ ] Written: [written-01](../written-01.md), all program questions

---

[← Preprocessor and Macros](11-c-preprocessor-macros.md) · [Index](../README.md)
