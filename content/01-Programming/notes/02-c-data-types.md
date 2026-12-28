# 02. Data Types, Variables, Constants and printf/scanf

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## Variables and identifiers

### What happens

A **variable** is a named place in memory that holds a value. When you write

```c
int balance = 5000;
```

three things happen. The compiler reserves enough memory for one `int` (4 bytes on today's computers). It remembers that the name `balance` refers to that place. And it stores the value 5000 there. The line is a **declaration** (it announces the name and its type) with an **initialization** (it gives the first value). In C every variable must be declared before it is used, and its type can't change later.

If a local variable is declared without a value, `int count;`, C does **not** set it to zero. It holds whatever bits were left in that memory, called a **garbage value**. Using it before assigning a value gives unpredictable results. (Global and `static` variables are different: they start at 0, note 06.)

The name of a variable, function or anything else you name is an **identifier**. The rules for identifiers are fixed:
- It may contain only letters, digits and the underscore `_`.
- It must not start with a digit.
- It must not be a **keyword** (a word reserved by C, like `int`, `while`, `return`).
- Upper and lower case are different: `Total`, `total` and `TOTAL` are three different names.

So `total_2`, `_rate` and `Int` are valid (`Int` is not the keyword `int`, because case matters). `2total` (starts with a digit), `net pay` (space), `net-pay` (hyphen), `amt$` (`$` is not in the standard set) and `float` (a keyword) are not.

### Key points

- Declaration gives a variable its name and type; initialization gives the first value.
- An uninitialized **local** variable holds **garbage**. Globals and statics start at **0**.
- Identifier: letters, digits, `_`; not starting with a digit; not a keyword; case-sensitive.
- Valid: `_x`, `x_1`, `Int`, `MAX`. Invalid: `1x`, `x-1`, `x y`, `x$`, `int`, `void`.
- C89 keywords (32): `auto break case char const continue default do double else enum extern float for goto if int long register return short signed sizeof static struct switch typedef union unsigned void volatile while`.
- `sizeof` is a keyword (an operator), not a function. `main`, `printf`, `NULL` and `include` are **not** keywords.

## Basic data types and their sizes

### What happens

Every variable has a **type**, and the type decides two things: how many bytes the variable takes, and what the bits mean. C has a few basic types:

- **`char`** holds one character, stored as a small number. It is always **1 byte**.
- **`int`** holds a whole number. Today it's almost always **4 bytes**. Old 16-bit compilers like Turbo C used **2 bytes**, which is why old question banks say 2.
- **`short`** and **`long`** are smaller and larger integers. `short` is usually 2 bytes. `long` is 4 bytes on Windows but 8 bytes on 64-bit Linux and macOS. `long long` (C99) is at least 8 bytes.
- **`float`** holds a number with a fractional part in 4 bytes, accurate to about 6–7 significant digits.
- **`double`** does the same in 8 bytes, accurate to about 15–16 digits. **`long double`** is at least as big as `double` (8, 12 or 16 bytes, depending on the system).
- **`void`** means "no value". It is used as a function's return type when it returns nothing, and in `void *`, a pointer to any type (note 08).

The C standard fixes only the **minimum** sizes and the order: `char` ≤ `short` ≤ `int` ≤ `long` ≤ `long long`. The exact sizes depend on the compiler and the machine. To find out, use the `sizeof` operator, which gives a size in bytes: `sizeof(int)` is 4 on a normal 64-bit PC. The one size that never changes is `sizeof(char)`, which is always 1.

Integer types come in **signed** (can be negative, the default for `int`) and **unsigned** (zero and positive only) versions. Both use the same number of bits; unsigned just uses them all for size. With 1 byte (8 bits) there are 2⁸ = 256 bit patterns. A `signed char` uses them for −128 to 127; an `unsigned char` uses them for 0 to 255. In general, n bits give a signed range of −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1 and an unsigned range of 0 to 2ⁿ − 1. For a 4-byte `int` that's −2,147,483,648 to 2,147,483,647. Whether plain `char` is signed or unsigned is up to the compiler (signed on most PCs).

### Key points

| Type | Typical size | Range (typical) | `printf` |
|---|---|---|---|
| `char` | **1 (always)** | −128 to 127 (signed) | `%c` (as a character), `%d` (as its code) |
| `unsigned char` | 1 | 0 to 255 | `%c`, `%d` |
| `short` | 2 | −32,768 to 32,767 | `%hd` |
| `int` | **4** (2 in Turbo C) | about ±2.1 billion | `%d` or `%i` |
| `unsigned int` | 4 | 0 to 4,294,967,295 | `%u` |
| `long` | 4 (Windows) / 8 (64-bit Linux) | | `%ld` |
| `long long` | 8 | | `%lld` |
| `float` | 4 | 6–7 digits precision | `%f` |
| `double` | 8 | 15–16 digits precision | `%f` in printf, **`%lf` in scanf** |
| `long double` | 8, 12 or 16 | | `%Lf` |
| any pointer | 8 on 64-bit, 4 on 32-bit | | `%p` |

- n bits: signed −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1; unsigned 0 to 2ⁿ − 1.
- Standard guarantees only `char` = 1 byte and the order `char ≤ short ≤ int ≤ long ≤ long long`.
- Signed is the default for `int`, `short`, `long`. Plain `char` may be either.
- `void` = no value. There are no variables of type `void`.
- C89 has no `bool` type: 0 is false and **any non-zero value is true**. C99 added `_Bool` and `<stdbool.h>` (`bool`, `true`, `false`).

## Overflow

### What happens

An `unsigned char` can hold 0 to 255. Store 255 in it and add 1. The real answer, 256, needs 9 bits (binary `1 0000 0000`), but the variable has only 8. The 9th bit is simply lost, and what's left is `0000 0000`, which is 0. So the value **wraps around** to 0, like a car's odometer rolling over from 999999 to 000000. Subtracting 1 from an unsigned 0 wraps the other way, to the largest value: for a 4-byte `unsigned int`, 4,294,967,295. For unsigned types this wrap-around is guaranteed by the standard.

For **signed** types, going past the maximum is **undefined behaviour** in the standard, meaning the language makes no promise about the result. On real machines, which store negatives in two's complement, a `signed char` holding 127 usually becomes −128 when 1 is added, and `INT_MAX + 1` usually becomes `INT_MIN`. Exam questions expect this wrap-around answer.

### Key points

- Unsigned overflow wraps: `unsigned char` 255 + 1 = **0**; `unsigned int` 0 − 1 = **4294967295** (`UINT_MAX`).
- Signed overflow is undefined behaviour; in practice `signed char` 127 + 1 = **−128**, `INT_MAX + 1` = `INT_MIN`.
- Limits are in `<limits.h>`: `CHAR_BIT` (8), `INT_MAX`, `INT_MIN`, `UINT_MAX`, `LONG_MAX`.

## Constants (literals)

### What happens

A value written directly in the code, like `100`, `3.5` or `'A'`, is a **literal** (also called a constant). Its form decides its type and even its value.

An integer literal can be written in three bases:
- Plain digits are **decimal**: `25` means twenty-five.
- A leading **`0`** means **octal** (base 8): `025` means 2 × 8 + 5 = **21**, not 25. And `010` is **8**. This leading zero is a classic trap. A literal like `08` is a compile error, because 8 is not an octal digit.
- A leading **`0x`** means **hexadecimal** (base 16): `0x1F` = 1 × 16 + 15 = **31**.

A number with a decimal point or an exponent is a floating literal and has type **`double`** by default: `3.14` and `2e3` (2 × 10³ = 2000.0) are doubles. A suffix changes the type: `3.14f` is a `float`, `100L` is a `long`, `100U` is `unsigned`, `100LL` is `long long`.

A **character literal** is one character in **single quotes**: `'A'`. It is really just a number, the character's code in the **ASCII** table: `'A'` is 65. One surprise in C (not C++): a character literal has type `int`, so `sizeof('A')` is **4**, not 1.

A **string literal** is text in **double quotes**: `"Bank"`. C stores it as an array of characters with an extra **null character `'\0'`** added at the end, so `"Bank"` takes **5 bytes**. That's why `'A'` and `"A"` are different things: `'A'` is the number 65, while `"A"` is a 2-byte array holding 65 and 0.

The ASCII codes worth knowing: `'0'` to `'9'` are 48 to 57, `'A'` to `'Z'` are 65 to 90, `'a'` to `'z'` are 97 to 122, a space is 32, and `'\0'` is 0. Lower case is always **32 more** than upper case, so `'a' - 'A'` is 32, `'a' - 32` is `'A'`, and a digit character minus `'0'` gives its value: `'7' - '0'` is 7.

A variable can also be made read-only with **`const`**: `const float RATE = 0.05;`. Any later attempt to assign to `RATE` is a compile error. Another way to name a constant is a macro, `#define RATE 0.05` (note 11); the difference is that a `const` variable has a type and the macro is just text replacement.

### Key points

- `025` is octal = **21**; `010` = **8**; `08` is an error. `0x1F` = **31**.
- `3.14` is a `double`; `3.14f` is a `float`. Suffixes: `L` long, `U` unsigned, `LL` long long, `f` float.
- `'A'` = 65 (single quotes, one character). `"A"` = string of **2 bytes** (`'A'` + `'\0'`).
- In C, `sizeof('A')` = **4** (type `int`); in C++ it is 1.
- ASCII: `'0'` = 48, `'A'` = 65, `'a'` = 97, space = 32, `'\0'` = 0. `'a' - 'A'` = 32.
- `const int x = 5;` read-only variable; assigning to it later is a compile error. It must be given its value when declared.

## printf and scanf

### What happens

`printf` prints a **format string**, replacing each **format specifier** (a `%` followed by a letter) with the next argument, in order. In

```c
int age = 25;
float rate = 7.5;
printf("Age %d, rate %.2f%%\n", age, rate);
```

`%d` is replaced by `age` printed as a decimal integer, `%.2f` by `rate` with exactly 2 digits after the point, and `%%` prints one `%` sign. The output is `Age 25, rate 7.50%`.

Between the `%` and the letter you can put a **width** and a **precision**. `%5d` prints the number in a field at least 5 characters wide, padded with spaces on the left: `   42`. `%-5d` pads on the right instead (left-justified): `42   `. `%05d` pads with zeros: `00042`. For floats, `%.2f` means 2 digits after the decimal point, and `%8.3f` means a field 8 wide with 3 decimals. For strings, `%.3s` prints only the first 3 characters. `printf` **rounds** when it cuts digits: `printf("%.2f", 3.14159)` prints `3.14`, and `printf("%.1f", 2.96)` prints `3.0`.

`printf` also **returns a value**: the number of characters it printed. So `printf("%d", printf("Hello"));` first runs the inner call, which prints `Hello` and returns 5, and then the outer call prints `5`. The output is `Hello5`.

`scanf` reads input in the same format language, but it needs the **address** of each variable, so it can store into it. That's what the `&` (address-of) operator gives:

```c
int age;
scanf("%d", &age);
```

Forgetting the `&` (`scanf("%d", age)`) compiles but passes the garbage value of `age` as if it were an address, which usually crashes the program. The one exception is reading a string into a character array: `scanf("%s", name);` needs no `&`, because an array name already gives an address (note 07). Also, `%s` stops reading at the first space, so it can't read a full name like `Karim Uddin` (use `fgets` for that). Finally, reading a `double` needs `%lf` in `scanf`, even though `printf` prints a double with `%f`.

Using the wrong specifier, like printing an `int` with `%f` or a `double` with `%d`, is undefined behaviour: the output is garbage, not a converted value.

### Key points

| Specifier | Prints |
|---|---|
| `%d` / `%i` | signed int |
| `%u` | unsigned int |
| `%ld`, `%lld` | long, long long |
| `%f` | float or double (6 decimals by default: `3.500000`) |
| `%e` | scientific: `1.234500e+03` |
| `%c` | one character |
| `%s` | string (until `'\0'`) |
| `%o`, `%x`, `%X` | octal, hex lower case, hex upper case (`255` gives `377`, `ff`, `FF`) |
| `%p` | pointer (address) |
| `%%` | a literal `%` |
| `%zu` | a `size_t`, such as the result of `sizeof` |

- Width and precision: `%5d` right-aligned in 5, `%-5d` left-aligned, `%05d` zero-padded, `%.2f` two decimals (rounded), `%.3s` first 3 characters.
- `printf` returns the **number of characters printed**; `printf("%d", printf("Hi"))` prints `Hi2`.
- `scanf` needs `&variable` (except for a char array with `%s`). `scanf` returns how many items it read successfully.
- `%s` in `scanf` stops at whitespace. Reading a double needs `%lf`.
- Other I/O: `getchar()`/`putchar()` one character; `puts(s)` prints a string and adds a newline; `gets` was removed in C11 because it can overflow the buffer; use `fgets`.

## Revision sheet

| Item | Fact |
|---|---|
| `sizeof(char)` | always 1 |
| `sizeof(int)` | 4 today (2 in Turbo C) |
| float vs double | 4 bytes (6–7 digits) vs 8 bytes (15–16 digits) |
| n-bit signed range | −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1 |
| `unsigned char` 255 + 1 | 0 |
| `signed char` 127 + 1 | −128 (in practice) |
| Uninitialized local | garbage |
| `010`, `0x10` | 8, 16 |
| `3.14` type | double |
| `sizeof('A')` in C | 4 |
| `"A"` size | 2 bytes |
| `'a' - 'A'` | 32 |
| `printf` returns | number of characters printed |
| `scanf` for double | `%lf` |
| `scanf` for char array | no `&` |
| Identifier | letter or `_` first; letters, digits, `_`; not a keyword |
| C89 keywords | 32 |

## Self-check (without looking)

- [ ] Which of these are valid identifiers: `_amt`, `2nd`, `Float`, `net-pay`, `total$`?
- [ ] What is the range of a 2-byte signed integer?
- [ ] What does an `unsigned int` holding 0 become after subtracting 1?
- [ ] What is the value of `017`? Of `0x2A`?
- [ ] Why is `sizeof("Bank")` 5?
- [ ] What does `printf("%d", printf("Dhaka"))` print?
- [ ] Why does `scanf` need `&`, and when doesn't it?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) questions 9–20
- [ ] Written: [written-01](../written-01.md) Q2

---

[← How a C Program Is Built and Run](01-c-program-build-run.md) · [Index](../README.md) · [Type Conversion →](03-c-type-conversion.md)
