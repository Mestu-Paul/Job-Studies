# Programming — MCQ Set 02: C control flow, functions and recursion, arrays and strings

> 35 questions · ~20 minutes · write your answers on the line at the bottom, then open the key. Assume a 64-bit PC: `int` is 4 bytes, pointers are 8 bytes.

**1.** What is printed?

```c
int x = 5;
if (x > 10)
    if (x > 20) printf("A");
else printf("B");
```

- a) A
- b) B
- c) AB
- d) Nothing

**2.** What is printed?

```c
int x = 5;
if (x = 0) printf("zero");
else printf("nonzero");
```

- a) zero
- b) nonzero
- c) Compile error
- d) zero nonzero

**3.** What is printed?

```c
int n = 2;
switch (n) {
    case 1: printf("one ");
    case 2: printf("two ");
    case 3: printf("three "); break;
    default: printf("other ");
}
```

- a) two three
- b) two
- c) two three other
- d) one two three

**4.** What is printed?

```c
int n = 7;
switch (n) {
    default: printf("D ");
    case 1: printf("one "); break;
    case 2: printf("two ");
}
```

- a) D
- b) D one two
- c) D one
- d) Nothing

**5.** A `switch` expression can NOT be of type:
- a) `char`
- b) `int`
- c) `enum`
- d) `float`

**6.** The body of a `do-while` loop runs at least:
- a) 0 times
- b) 2 times
- c) Depends on the condition
- d) 1 time

**7.** What is printed?

```c
int i;
for (i = 0; i < 5; i++);
printf("%d", i);
```

- a) 5
- b) 01234
- c) 012345
- d) 4

**8.** How many times does `for (i = 10; i > 0; i -= 3)` run its body?
- a) 3
- b) 5
- c) 4
- d) 10

**9.** What is printed?

```c
int i = 0;
while (i++ < 3) printf("%d", i);
```

- a) 012
- b) 0123
- c) 12
- d) 123

**10.** How many times does `c++` run?

```c
for (i = 0; i < 3; i++)
    for (j = 0; j < 4; j++)
        c++;
```

- a) 7
- b) 9
- c) 16
- d) 12

**11.** What is printed?

```c
for (i = 1; i <= 10; i++) {
    if (i % 3 == 0) continue;
    if (i == 8) break;
    printf("%d", i);
}
```

- a) 1245
- b) 12457
- c) 124578
- d) 1234567

**12.** In a `while` loop, `continue` placed before the update statement may cause:
- a) A compile error
- b) An infinite loop
- c) One value skipped
- d) The loop to end

**13.** Which is a valid function prototype?
- a) `int f(int a, b);`
- b) `int f(int, int);`
- c) `f(int a, int b) int;`
- d) `int f(int a; int b);`

**14.** What is printed?

```c
void swap(int a, int b) { int t = a; a = b; b = t; }

int x = 1, y = 2;
swap(x, y);
printf("%d %d", x, y);
```

- a) 1 2
- b) 2 1
- c) 2 2
- d) 1 1

**15.** What does `f(3)` print?

```c
void f(int n) {
    if (n > 0) { f(n - 1); printf("%d", n); }
}
```

- a) 321
- b) 3210
- c) 0123
- d) 123

**16.** What does `g(3)` print?

```c
void g(int n) {
    if (n == 0) return;
    printf("%d", n);
    g(n - 1);
    printf("%d", n);
}
```

- a) 321123
- b) 123321
- c) 321321
- d) 123123

**17.** How many calls in total does recursive `fib(5)` make (with `fib(0)` and `fib(1)` as base cases)?
- a) 5
- b) 9
- c) 15
- d) 8

**18.** `f()` is called three times. What is printed?

```c
void f(void) {
    static int c = 0;
    int a = 0;
    c++; a++;
    printf("%d%d ", c, a);
}
```

- a) 11 22 33
- b) 11 21 31
- c) 11 11 11
- d) 10 20 30

**19.** The default value of a `static` local variable is:
- a) 0
- b) Garbage
- c) 1
- d) NULL

**20.** Taking the address of a `register` variable with `&` gives:
- a) Its address
- b) A run-time error
- c) A compile error
- d) 0

**21.** `extern int total;` does what?
- a) Defines `total`
- b) Sets `total` to 0
- c) Makes `total` local
- d) Declares `total`

**22.** A `static` global variable can be used in:
- a) All files
- b) This file only
- c) This function only
- d) `main` only

**23.** Tower of Hanoi with 4 disks needs how many moves at minimum?
- a) 8
- b) 16
- c) 15
- d) 7

**24.** A recursive function with no base case usually ends in:
- a) A compile error
- b) Stack overflow
- c) Returning 0
- d) Heap overflow

**25.** What is printed?

```c
int a[5] = {1, 2};
printf("%d", a[3]);
```

- a) 0
- b) Garbage
- c) 2
- d) Error

**26.** For `int b[] = {4, 5, 6};`, what is `sizeof(b) / sizeof(b[0])`?
- a) 12
- b) 4
- c) 3
- d) 6

**27.** Inside `void f(int a[])`, what is `sizeof(a)` on a 64-bit PC?
- a) 4
- b) 12
- c) 20
- d) 8

**28.** For `int a[] = {10, 20, 30};`, what is `2[a]`?
- a) 20
- b) 30
- c) Error
- d) Garbage

**29.** `int a[3][4]` starts at address 1000, with 4-byte ints, stored row-major. The address of `a[2][1]` is:
- a) 1036
- b) 1020
- c) 1024
- d) 1040

**30.** C stores a 2-D array in:
- a) Row-major order
- b) Column-major order
- c) Diagonal order
- d) Random order

**31.** For `char s[] = "Bank";`, what are `sizeof(s)` and `strlen(s)`?
- a) 4 4
- b) 5 4
- c) 4 5
- d) 5 5

**32.** For `char t[10] = "Bank";`, what are `sizeof(t)` and `strlen(t)`?
- a) 10 4
- b) 5 4
- c) 10 5
- d) 4 4

**33.** `strcmp("Apple", "apple")` returns:
- a) 0
- b) A positive value
- c) A negative value
- d) An error

**34.** What is `strlen` of `char x[] = "abc\0def";`?
- a) 7
- b) 8
- c) 3
- d) 6

**35.** What happens here?

```c
char *p = "Hello";
p[0] = 'J';
printf("%s", p);
```

- a) Prints `Jello`
- b) Prints `Hello`
- c) Undefined behaviour
- d) Compile error

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | d | Dangling else: the `else` belongs to the inner `if`. The outer `if (x > 10)` is false, so nothing runs |
| 2 | b | `x = 0` assigns 0; the condition is 0 (false), so the `else` runs |
| 3 | a | Jumps to `case 2`, falls through into `case 3`, stops at `break` |
| 4 | c | No case matches, so it jumps to `default`, falls into `case 1`, then `break` |
| 5 | d | The expression must be an integer type (`char`, `int`, `enum` are fine); `float` is a compile error |
| 6 | d | Exit-controlled: the condition is checked after the body, so it runs once even if false |
| 7 | a | The `;` is an empty body; the loop just counts to 5, then `printf` runs once |
| 8 | c | i = 10, 7, 4, 1; then −2 fails |
| 9 | d | Compares 0, 1, 2 (true) but prints the incremented value: 1, 2, 3 |
| 10 | d | 3 outer runs × 4 inner runs = 12 |
| 11 | b | 3 and 6 are skipped by `continue`; at 8 `break` ends the loop |
| 12 | b | `continue` jumps to the condition, skipping the update, so the variable never changes |
| 13 | b | Parameter names are optional; each parameter needs its own type, separated by commas |
| 14 | a | Call by value: `swap` works on copies; `x` and `y` don't change |
| 15 | d | The print is after the recursive call, so values print on the way back: 1, 2, 3 |
| 16 | a | Print before the call gives 3 2 1; print after gives 1 2 3 |
| 17 | c | fib(5) = 1 + fib(4) calls (9) + fib(3) calls (5) = 15 |
| 18 | b | `c` is static (initialised once, keeps counting); `a` is a new variable each call |
| 19 | a | Static and global variables are zero-initialised; locals (`auto`) hold garbage |
| 20 | c | A register variable may have no memory address, so `&` is not allowed |
| 21 | d | `extern` only declares a variable defined elsewhere; it creates no storage |
| 22 | b | `static` on a global limits it to the file it is defined in |
| 23 | c | 2ⁿ − 1 = 2⁴ − 1 = 15 |
| 24 | b | Each call adds a stack frame until the stack runs out |
| 25 | a | Missing initializers are set to 0: the array is 1 2 0 0 0 |
| 26 | c | 12 bytes / 4 bytes = 3 elements |
| 27 | d | An array parameter is really a pointer, so `sizeof` gives the pointer size, 8 |
| 28 | b | `2[a]` = `*(2 + a)` = `a[2]` = 30 |
| 29 | a | 1000 + (2 × 4 + 1) × 4 = 1036. 1020 is the column-major answer |
| 30 | a | C uses row-major order: row 0, then row 1, and so on |
| 31 | b | 4 letters + `'\0'` = 5 bytes; `strlen` counts only the letters |
| 32 | a | `sizeof` is the declared array size, 10; `strlen` stops at the first `'\0'` |
| 33 | c | 'A' (65) is less than 'a' (97), so the result is negative |
| 34 | c | `strlen` stops at the first `'\0'`, after "abc" |
| 35 | c | `p` points to a string literal in read-only memory; modifying it is undefined (usually a crash) |

</details>
