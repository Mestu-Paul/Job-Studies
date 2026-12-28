# Programming — MCQ Set 01: C build process, data types, conversion, operators

> 40 questions · ~22 minutes · write your answers on the line at the bottom, then open the key. Assume a 64-bit PC: `int` is 4 bytes, `char` is 8 bits.

**1.** Execution of a C program begins at:
- a) The first function in the file
- b) The `#include` line
- c) The function named `start`
- d) `main()`

**2.** The correct order of the build stages is:
- a) Compile, preprocess, assemble, link
- b) Preprocess, assemble, compile, link
- c) Compile, assemble, preprocess, link
- d) Preprocess, compile, assemble, link

**3.** Which tool fills in the address of `printf` from the C library?
- a) Preprocessor
- b) Compiler
- c) Assembler
- d) Linker

**4.** A program compiles but has no `main()`. The error is reported at:
- a) Compile time
- b) Run time
- c) Preprocessing
- d) Link time

**5.** The assembler produces which kind of file?
- a) `.i`
- b) `.s`
- c) `.o`
- d) `.c`

**6.** Dividing an `int` variable by another `int` variable that holds 0 causes a:
- a) Syntax error
- b) Linker error
- c) Run-time error
- d) Logical error

**7.** C was developed at Bell Labs in:
- a) 1969
- b) 1972
- c) 1978
- d) 1983

**8.** Which is TRUE of an interpreter?
- a) Translates the whole program first
- b) Produces an executable file
- c) Stops at the first error it meets
- d) Runs faster than compiled code

**9.** Which identifier is valid?
- a) `2ndRate`
- b) `_rate2`
- c) `net-pay`
- d) `float`

**10.** Which of these is a C keyword?
- a) `main`
- b) `printf`
- c) `sizeof`
- d) `include`

**11.** `sizeof(char)` is:
- a) 1
- b) 2
- c) Compiler-dependent
- d) 4

**12.** The range of a 2-byte signed integer is:
- a) −32768 to 32767
- b) −32767 to 32768
- c) 0 to 65535
- d) −32767 to 32767

**13.** What is printed?

```c
unsigned char c = 255;
c = c + 1;
printf("%d", c);
```

- a) 256
- b) −1
- c) 255
- d) 0

**14.** What is printed by `printf("%d", 010 + 0x10);`?
- a) 20
- b) 24
- c) 18
- d) 26

**15.** In C, `sizeof('A')` is:
- a) 1
- b) 2
- c) 8
- d) 4

**16.** `sizeof("Dhaka")` is:
- a) 5
- b) 6
- c) 4
- d) 8

**17.** What is printed by `printf("%d", printf("Bank"));`?
- a) `Bank4`
- b) `4Bank`
- c) `Bank5`
- d) `Bank`

**18.** Which specifier reads a `double` with `scanf`?
- a) `%f`
- b) `%d`
- c) `%lf`
- d) `%Lf`

**19.** What is printed by `printf("%05.1f", 3.14159);`?
- a) `003.1`
- b) `3.100`
- c) `03.14`
- d) `00003`

**20.** What is printed by `printf("%c", 'a' - 32);`?
- a) `a`
- b) `A`
- c) `65`
- d) Error

**21.** What is printed?

```c
float f = 7 / 2;
printf("%.1f", f);
```

- a) 3.5
- b) 3
- c) 4.0
- d) 3.0

**22.** What is printed?

```c
if (-1 < 1u) printf("yes");
else printf("no");
```

- a) yes
- b) no
- c) Compile error
- d) Undefined

**23.** What is printed by `printf("%.1f %.1f", (float)7 / 2, (float)(7 / 2));`?
- a) 3.5 3.5
- b) 3.0 3.0
- c) 3.5 3.0
- d) 3.0 3.5

**24.** What is printed?

```c
int i = -3.9;
printf("%d", i);
```

- a) −4
- b) −3
- c) 4
- d) 0

**25.** With 8-bit signed `char`, what is printed?

```c
char ch = 300;
printf("%d", ch);
```

- a) 300
- b) 44
- c) −44
- d) 255

**26.** What is printed?

```c
float x = 0.5;
if (x == 0.5) printf("Equal");
else printf("Not equal");
```

- a) Equal
- b) Not equal
- c) Compile error
- d) Undefined

**27.** What is printed by `printf("%d", 'A' + 'B');`?
- a) 131
- b) AB
- c) 65 66
- d) Error

**28.** What is printed by `printf("%d %d", -7 % 3, 7 % -3);`?
- a) 1 −1
- b) −1 −1
- c) −1 1
- d) 2 −2

**29.** What is the value of `j`?

```c
int i = 5;
int j = i++ + ++i;
```

- a) 11
- b) 12
- c) 10
- d) Undefined

**30.** What is printed?

```c
int a = 5, b;
b = a++ * 2;
printf("%d %d", a, b);
```

- a) 6 12
- b) 5 10
- c) 6 10
- d) 5 12

**31.** What is printed by `printf("%d", 3 > 2 > 1);`?
- a) 1
- b) 3
- c) Error
- d) 0

**32.** What is printed?

```c
int a = 0, b = 5;
if (a && b++);
printf("%d", b);
```

- a) 6
- b) 0
- c) 5
- d) 1

**33.** What is printed by `printf("%d %d", 6 & 3, 6 | 3);`?
- a) 2 7
- b) 7 2
- c) 1 7
- d) 2 5

**34.** What is printed by `printf("%d", ~0);`?
- a) −1
- b) 0
- c) 1
- d) 255

**35.** What is printed?

```c
int x;
x = 1, 2, 3;
printf("%d", x);
```

- a) 1
- b) 3
- c) 6
- d) Error

**36.** What is printed?

```c
int k = 5;
int s = sizeof(k++);
printf("%d %d", k, s);
```

- a) 6 4
- b) 6 5
- c) 5 5
- d) 5 4

**37.** What is printed by `printf("%d", 2 + 3 * 4 % 5);`?
- a) 4
- b) 5
- c) 0
- d) 2

**38.** Which operator groups right to left?
- a) `+`
- b) `==`
- c) `=`
- d) `&&`

**39.** Which operator has the lowest precedence?
- a) `=`
- b) `,`
- c) `?:`
- d) `||`

**40.** What is printed?

```c
int x = 4;
printf("%d", x & 1 == 0);
```

- a) 1
- b) 0
- c) 4
- d) Error

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | d | Execution always starts at `main`, wherever it is in the file |
| 2 | d | Preprocess (`#` lines), compile (to assembly), assemble (to object code), link (with libraries) |
| 3 | d | The object file only says "call printf"; the linker joins it with the library and fills in the address |
| 4 | d | Each file compiles; the start-up code can't find `main`, so the linker fails ("undefined reference") |
| 5 | c | `.i` is preprocessed source, `.s` is assembly, `.o` is the object file the assembler writes |
| 6 | c | It compiles and links fine; the division fails while running. A logical error gives a wrong answer with no failure |
| 7 | b | Dennis Ritchie, 1972, to rewrite UNIX. 1978 is the K&R book; 1983 is C++ |
| 8 | c | An interpreter runs line by line and stops at the first error. It makes no executable and is slower |
| 9 | b | `_` may start a name. Digits can't start one; `-` isn't allowed; `float` is a keyword |
| 10 | c | `sizeof` is a keyword (an operator). `main` and `printf` are function names; `include` is a directive word |
| 11 | a | The standard fixes `sizeof(char)` at 1. Other sizes are compiler-dependent |
| 12 | a | 16 bits signed: −2¹⁵ to 2¹⁵ − 1. 0 to 65535 is unsigned |
| 13 | d | 256 needs 9 bits; unsigned wraps around to 0 |
| 14 | b | `010` is octal 8, `0x10` is hex 16; 8 + 16 = 24 |
| 15 | d | In C a character literal has type `int`, so 4. In C++ it would be 1 |
| 16 | b | 5 letters plus the `'\0'` = 6 bytes |
| 17 | a | The inner call prints `Bank` and returns 4 (characters printed); the outer call prints 4 |
| 18 | c | `scanf` needs `%lf` for double; `%f` is for float. `%Lf` is long double |
| 19 | a | One decimal gives `3.1` (3 characters); width 5 with `0` flag pads with zeros: `003.1` |
| 20 | b | 'a' is 97; 97 − 32 = 65, printed with `%c` as `A` |
| 21 | d | `7 / 2` is integer division (3) **before** it is stored in the float; `%.1f` prints 3.0 |
| 22 | b | −1 is converted to unsigned (4294967295), which is not less than 1 |
| 23 | c | The cast makes 7 a float before dividing (3.5); in the second, `7 / 2` is 3 before the cast |
| 24 | b | Converting to int cuts toward zero: −3.9 becomes −3 (no rounding) |
| 25 | b | Only the low 8 bits are kept: 300 = 1 0010 1100, low 8 bits = 0010 1100 = 44 |
| 26 | a | 0.5 is stored exactly in binary, so float and double are equal. (0.1 would print "Not equal") |
| 27 | a | Chars are promoted to int: 65 + 66 = 131 |
| 28 | c | The sign of `%` follows the left operand: −7 % 3 = −1, 7 % −3 = 1 |
| 29 | d | `i` is changed twice in one expression without a sequence point: undefined behaviour |
| 30 | c | Postfix: `b` uses the old 5 (5 × 2 = 10), then `a` becomes 6 |
| 31 | d | `3 > 2` is 1, then `1 > 1` is 0 |
| 32 | c | `a` is 0, so `&&` short-circuits and `b++` never runs |
| 33 | a | 110 & 011 = 010 (2); 110 \| 011 = 111 (7) |
| 34 | a | All bits 1 is −1 in two's complement (`~x` = −x − 1) |
| 35 | a | `=` binds tighter than `,`: the line is `(x = 1), 2, 3;` |
| 36 | d | `sizeof` does not evaluate its operand, so `k` stays 5; size of int is 4 |
| 37 | a | `*` and `%` first, left to right: 3 × 4 = 12, 12 % 5 = 2; then 2 + 2 = 4 |
| 38 | c | Assignment, unary operators and `?:` group right to left; `+`, `==`, `&&` left to right |
| 39 | b | The comma operator is the lowest of all, below assignment |
| 40 | b | `==` binds tighter than `&`: `x & (1 == 0)` = `4 & 0` = 0 |

</details>
