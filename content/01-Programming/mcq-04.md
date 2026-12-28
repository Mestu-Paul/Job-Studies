# Programming — MCQ Set 04: C preprocessor and macros, mixed output tracing

> 35 questions · ~25 minutes · write your answers on the line at the bottom, then open the key. Trace on paper. Assume a 64-bit PC: `int` is 4 bytes.

**1.** With `#define SQ(x) x*x`, what is `SQ(2+3)`?
- a) 25
- b) 11
- c) 13
- d) 10

**2.** With `#define SQ(x) ((x)*(x))`, what is `SQ(2+3)`?
- a) 25
- b) 11
- c) 13
- d) 10

**3.** With `#define ADD(a,b) a+b`, what is `ADD(2,3)*2`?
- a) 10
- b) 12
- c) 7
- d) 8

**4.** With `#define SQ(x) (x)*(x)`, what is `10 / SQ(2)`?
- a) 2
- b) 2.5
- c) 10
- d) 20

**5.** `#include "bank.h"` looks for the file in:
- a) System folders only
- b) The current folder first
- c) The current folder only
- d) The compiler folder only

**6.** An advantage of a macro over a function is:
- a) Type checking
- b) Smaller code
- c) Easier debugging
- d) No call overhead

**7.** With `#define STR(x) #x`, what does `printf("%s", STR(Bank));` print?
- a) Bank
- b) x
- c) "x"
- d) Error

**8.** An include guard (`#ifndef` / `#define` / `#endif`) prevents:
- a) Infinite loops
- b) Missing `main`
- c) Double inclusion
- d) Macro side effects

**9.** A program is run as `./prog Dhaka Bank`. What is `argc`?
- a) 2
- b) 3
- c) 1
- d) 4

**10.** `argv[0]` holds:
- a) The first argument
- b) `argc`
- c) NULL
- d) The program name

**11.** What is printed?

```c
int i, s = 0;
for (i = 1; i <= 5; i++) {
    if (i == 3) continue;
    s += i;
}
printf("%d %d", s, i);
```

- a) 12 6
- b) 12 5
- c) 15 6
- d) 10 5

**12.** What is printed?

```c
int a = 10, b = 3;
printf("%d %d", a / b * b, a % b * b);
```

- a) 10 3
- b) 10 1
- c) 9 3
- d) 9 1

**13.** What is printed?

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

- a) 4
- b) 7
- c) 0
- d) 8

**14.** What is printed?

```c
int f(int n) { static int s = 0; s += n; return s; }

printf("%d ", f(1));
printf("%d ", f(2));
printf("%d", f(3));
```

- a) 1 2 3
- b) 1 3 5
- c) 6 6 6
- d) 1 3 6

**15.** What does `r(5)` print?

```c
void r(int n) {
    if (n <= 0) return;
    printf("%d ", n);
    r(n - 2);
    printf("%d ", n);
}
```

- a) 5 3 1 1 3 5
- b) 5 3 1 5 3 1
- c) 1 3 5 5 3 1
- d) 5 3 1

**16.** What is printed?

```c
char s[] = "BANK";
for (int i = 0; s[i] != '\0'; i++)
    s[i] = s[i] + 1;
printf("%s", s);
```

- a) BANK
- b) ABMJ
- c) CBOL
- d) bank

**17.** What is printed?

```c
int n = 1200, rev = 0;
while (n > 0) {
    rev = rev * 10 + n % 10;
    n /= 10;
}
printf("%d", rev);
```

- a) 0021
- b) 21
- c) 2100
- d) 1200

**18.** What is printed?

```c
int i = 0, c = 0;
while (i < 10) { i += 3; c++; }
printf("%d %d", i, c);
```

- a) 9 3
- b) 10 4
- c) 12 3
- d) 12 4

**19.** What is printed?

```c
int i = 5;
while (i --> 0) printf("%d", i);
```

- a) 43210
- b) 54321
- c) 4321
- d) 543210

**20.** What is printed?

```c
int x = 10;
{ int x = 20; x++; }
printf("%d", x);
```

- a) 21
- b) 20
- c) 10
- d) 11

**21.** What is printed?

```c
int i = 1;
while (i <= 100) i *= 2;
printf("%d", i);
```

- a) 64
- b) 128
- c) 100
- d) 256

**22.** What is printed?

```c
int a[] = {1, 2, 3, 4, 5};
int *p = a + 4;
while (p >= a) { printf("%d", *p); p -= 2; }
```

- a) 54321
- b) 135
- c) 42
- d) 531

**23.** What is printed by `printf("%zu", strlen("Hello" + 2));`?
- a) 3
- b) 5
- c) 7
- d) 2

**24.** What is printed?

```c
int x = 0;
int y = x++ ? 10 : 20;
printf("%d %d", x, y);
```

- a) 1 10
- b) 0 20
- c) 1 20
- d) 0 10

**25.** How many times does `count++` run?

```c
for (int i = 0; i < 5; i++)
    for (int j = i; j < 5; j++)
        count++;
```

- a) 25
- b) 15
- c) 10
- d) 20

**26.** What is printed?

```c
int x = 1;
do { x *= 3; } while (x < 50);
printf("%d", x);
```

- a) 81
- b) 27
- c) 243
- d) 50

**27.** What is printed?

```c
int a = 5, b = 10;
a ^= b; b ^= a; a ^= b;
printf("%d %d", a, b);
```

- a) 5 10
- b) 15 5
- c) 10 5
- d) 0 0

**28.** What is `f(6)`?

```c
int f(int n) { return n <= 1 ? n : f(n - 1) + f(n - 2); }
```

- a) 6
- b) 5
- c) 13
- d) 8

**29.** What is `f(9045)`?

```c
int f(int n) {
    if (n == 0) return 0;
    return n % 10 + f(n / 10);
}
```

- a) 18
- b) 5409
- c) 9
- d) 14

**30.** What is printed?

```c
int x = 7;
printf("%d", x > 5 ? x < 10 ? 1 : 2 : 3);
```

- a) 2
- b) 1
- c) 3
- d) Error

**31.** What is printed?

```c
char c = 'A';
c += 2;
printf("%c %d", c, c);
```

- a) A 65
- b) C 65
- c) C 67
- d) B 66

**32.** What is printed?

```c
void f(int *p) { *p = *p * 2; p = NULL; }

int x = 5;
f(&x);
printf("%d", x);
```

- a) 5
- b) Crash
- c) 0
- d) 10

**33.** What is printed?

```c
int a[] = {2, 0, 1};
printf("%d", a[a[a[0]]]);
```

- a) 0
- b) 1
- c) 2
- d) Error

**34.** What is printed?

```c
int i = 0;
printf("%d", i = 5 == 5);
```

- a) 5
- b) 1
- c) 0
- d) Error

**35.** What is printed?

```c
int x = 1;
switch (x) {
    case 1: x++;
    case 2: x++;
    default: x++;
}
printf("%d", x);
```

- a) 2
- b) 3
- c) 4
- d) 1

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | Text replacement gives `2+3*2+3` = 2 + 6 + 3 = 11 |
| 2 | a | Full brackets give `((2+3)*(2+3))` = 25 |
| 3 | d | `2+3*2` = 2 + 6 = 8 |
| 4 | c | `10/(2)*(2)`: `/` and `*` go left to right, (10 / 2) × 2 = 10. The outer brackets are missing |
| 5 | b | Quotes: current folder first, then system folders. Angle brackets: system folders |
| 6 | d | The code is pasted in place, so there is no call. Macros have no type checking, make code bigger and are harder to debug |
| 7 | a | `#x` turns the argument into a string literal: `"Bank"` |
| 8 | c | The second time the header is included, its guard macro is already defined, so the content is skipped |
| 9 | b | The program name counts: `./prog`, `Dhaka`, `Bank` |
| 10 | d | `argv[0]` is the program name; the first real argument is `argv[1]` |
| 11 | a | s = 1 + 2 + 4 + 5 = 12; the loop ends when i becomes 6 |
| 12 | c | 10 / 3 = 3, × 3 = 9. 10 % 3 = 1, × 3 = 3 |
| 13 | b | Jumps to `case 2` (x = 4), falls into `case 3` (x = 7), then `break` |
| 14 | d | The static `s` keeps its value: 1, then 1 + 2 = 3, then 3 + 3 = 6 |
| 15 | a | Prints before the call on the way down (5 3 1), and after it on the way back (1 3 5) |
| 16 | c | Each code goes up by 1: B to C, A to B, N to O, K to L |
| 17 | b | Digits taken from the right: 0, 0, 2, 1. rev goes 0, 0, 2, 21. Leading zeros vanish in an int |
| 18 | d | i = 3, 6, 9 (still < 10), 12; four runs |
| 19 | a | `i-- > 0`: compares 5 (true), then i is 4 and is printed; the last true compare is 1, printing 0 |
| 20 | c | The inner `x` is a separate variable that exists only inside the braces |
| 21 | b | 1, 2, 4, ..., 64 (≤ 100, so doubled once more) = 128 |
| 22 | d | p starts at a[4] (5), then a[2] (3), then a[0] (1); then p is before the array |
| 23 | a | `"Hello" + 2` points to `"llo"`, length 3 |
| 24 | c | The condition uses the old value 0 (false), so y = 20; then x is 1 |
| 25 | b | The inner loop runs 5, 4, 3, 2, 1 times: 15 |
| 26 | a | x = 3, 9, 27 (all < 50), 81 (stop) |
| 27 | c | Three XORs swap the values without a temporary |
| 28 | d | Fibonacci: 0 1 1 2 3 5 8, so f(6) = 8 |
| 29 | a | Sum of digits: 9 + 0 + 4 + 5 = 18 |
| 30 | b | `?:` groups right to left: `x > 5 ? (x < 10 ? 1 : 2) : 3`; both are true, so 1 |
| 31 | c | 'A' + 2 is 'C', code 67 |
| 32 | d | `*p` changes `x` to 10; setting the local copy of `p` to NULL doesn't affect the caller |
| 33 | a | a[0] = 2, a[2] = 1, a[1] = 0 |
| 34 | b | `==` binds tighter than `=`: `i = (5 == 5)` = 1 |
| 35 | c | No `break`s: case 1, case 2 and default all run, so x goes 2, 3, 4 |

</details>
