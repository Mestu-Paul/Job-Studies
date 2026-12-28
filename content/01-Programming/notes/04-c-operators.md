# 04. Operators and Precedence

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## Arithmetic operators and `%`

### What happens

C has the usual `+`, `-`, `*`, `/`, plus `%`, the **modulus** (remainder) operator. `17 % 5` is 2, because 17 = 3 × 5 + 2. Remainders are used constantly: `n % 2 == 0` tests whether `n` is even, and `n % 10` gives the last digit of `n`, while `n / 10` removes it. A loop that keeps doing `digit = n % 10; n = n / 10;` takes a number apart digit by digit, which is how "reverse a number" and "sum of digits" programs work.

`%` works **only on integers**. `5.0 % 2` is a compile error; for floating values use `fmod()` from `<math.h>`.

With negative numbers, two rules work together. Integer division cuts toward zero, so `-7 / 2` is −3. And C guarantees that `(a / b) * b + a % b == a`. Put −7 and 2 into that: (−3) × 2 + r = −7, so r = −1. In short, **the sign of `%`'s result is the sign of the left operand** (the dividend): `-7 % 3` is −1, `7 % -3` is 1, and `-7 % -3` is −1. (This is fixed since C99; Python is different: `-7 % 3` is 2 in Python.)

### Key points

- `%` is the remainder; integers only (`5.0 % 2` is a compile error).
- `n % 10` = last digit; `n / 10` = drop the last digit; `n % 2 == 0` = even.
- Sign of `a % b` follows **`a`**: `-7 % 3` = −1, `7 % -3` = 1.
- Integer division cuts toward zero: `-7 / 2` = −3.

## Increment and decrement: `++` and `--`

### What happens

`x++` and `++x` both add 1 to `x`. On a line by themselves (`x++;` or `++x;`) they do exactly the same thing. They differ only when the **value of the expression** is used for something else.

Start with `int i = 5;` and run `int j = i++ + 10;`. The **postfix** form `i++` means "use the old value, then increment". So the expression uses 5, `j` becomes 5 + 10 = 15, and `i` becomes 6.

Start again with `i = 5` and run `int j = ++i * 2;`. The **prefix** form `++i` means "increment first, then use the new value". So `i` becomes 6 first, and `j` becomes 6 × 2 = 12.

`--` works the same way with subtraction. `++` and `--` need a variable to change, so `5++` or `(a + b)++` are compile errors.

One warning: changing the same variable **twice** in one expression, or changing it and also reading it elsewhere in the same expression, is **undefined behaviour** in C. `i = i++;`, `i++ + ++i` and `a[i] = i++` have no single correct answer; different compilers really do print different results. If an exam offers such an expression, "undefined" or "compiler-dependent" is the right choice.

### Key points

- `i++` (postfix): use the old value, then add 1. `++i` (prefix): add 1, then use the new value.
- With `i = 5`: `j = i++;` gives j = 5, i = 6. `j = ++i;` gives j = 6, i = 6.
- `x = 5; y = x-- * 2;` gives y = 10, x = 4.
- Only variables can be incremented: `5++` is an error.
- `i = i++`, `i++ + ++i`, `a[i] = i++` are **undefined behaviour**.

## Relational and logical operators

### What happens

The relational operators `<`, `>`, `<=`, `>=` and the equality operators `==`, `!=` compare two values. In C the result is an **`int`: 1 for true, 0 for false**. So `printf("%d", 5 > 3)` prints 1.

That leads to a classic trap: `3 > 2 > 1`. In mathematics it's true. In C, the operators run left to right: `3 > 2` is true, which is the int **1**, and then `1 > 1` is false, **0**. Likewise `1 < 2 < 3` gives `(1 < 2) < 3`, which is `1 < 3`, which is 1. To test a range, write `a < b && b < c`.

The logical operators combine conditions: `&&` (AND), `||` (OR) and `!` (NOT). Any non-zero value counts as true. So `!5` is 0, `!0` is 1, and `!!7` is 1 (a double NOT turns any true value into exactly 1).

`&&` and `||` have a special behaviour called **short-circuit evaluation**: they stop as soon as the answer is known. For `a && b`, if `a` is false, the whole thing must be false, so **`b` is never evaluated**. For `a || b`, if `a` is true, the whole thing must be true, so `b` is skipped. This matters when the second part has a side effect:

```c
int a = 0, b = 5;
if (a && b++) { }
printf("%d", b);     // 5: b++ never ran, because a was 0
```

Short-circuiting is also what makes `if (p != NULL && *p > 0)` safe: if `p` is NULL, the second part, which would read through a bad pointer, never runs.

### Key points

- Comparisons give **1 or 0** (an int).
- `3 > 2 > 1` = **0**; `1 < 2 < 3` = 1; `5 == 5 == 1` = 1. They are evaluated left to right, two at a time.
- `!` of any non-zero is 0; `!0` is 1.
- **Short-circuit:** `a && b` skips `b` when `a` is false; `a || b` skips `b` when `a` is true.
- `int c = 0; int d = c++ && c++;` gives d = 0, c = 1 (the second `c++` never runs).
- Don't confuse `=` (assignment) with `==` (comparison): `if (x = 0)` assigns 0 and is always false.

## Bitwise operators

### What happens

Bitwise operators work on the individual **bits** of integers. Take 5 (binary `0101`) and 3 (binary `0011`):

- `5 & 3`: AND each pair of bits, 1 only where both are 1: `0001` = **1**.
- `5 | 3`: OR, 1 where either is 1: `0111` = **7**.
- `5 ^ 3`: XOR, 1 where the bits differ: `0110` = **6**.
- `~5`: NOT, flips every bit. For a signed int stored in two's complement, `~x` equals **−x − 1**, so `~5` is **−6**.

The shift operators move all the bits left or right. `x << n` shifts left by n places, filling with zeros on the right; each shift left multiplies by 2, so `1 << 3` is 8 and `5 << 1` is 10. `x >> n` shifts right; for a non-negative number each shift divides by 2 (cutting off the remainder), so `20 >> 2` is 5. Shifting a **negative** number right is implementation-defined; most compilers keep the sign, so `-8 >> 1` is −4.

Common uses: `n & 1` is 1 when `n` is odd (it tests the last bit), and `n & (n - 1)` is 0 exactly when `n` is a power of 2. XOR can swap two variables without a temporary: `a ^= b; b ^= a; a ^= b;`.

Don't confuse `&` with `&&`: `5 & 2` is 0 (no common bits), but `5 && 2` is 1 (both are true).

### Key points

- `&` AND, `|` OR, `^` XOR, `~` NOT, `<<` left shift, `>>` right shift.
- `5 & 3` = 1, `5 | 3` = 7, `5 ^ 3` = 6, `~5` = −6 (`~x` = −x − 1).
- `x << n` = x × 2ⁿ; `x >> n` = x / 2ⁿ for non-negative x.
- `n & 1` tests odd; `n & (n - 1) == 0` tests power of 2 (for n > 0); `x ^ x` = 0.
- `&` is bitwise, `&&` is logical: `5 & 2` = 0, `5 && 2` = 1.

## Assignment, conditional, comma and sizeof

### What happens

**Assignment** `=` stores a value and is itself an expression whose value is the value stored. Because assignment groups **right to left**, `a = b = c = 7;` works: `c = 7` runs first and has the value 7, then `b = 7`, then `a = 7`. The **compound** forms combine an operation and assignment: `x += 3` means `x = x + 3`, and similarly `-=`, `*=`, `/=`, `%=`, `&=`, `|=`, `^=`, `<<=`, `>>=`. Note that `x *= 2 + 3` means `x = x * (2 + 3)`, not `x * 2 + 3`, because the whole right side is worked out first.

The **conditional (ternary)** operator `cond ? a : b` is a short if-else that produces a value: if `cond` is true the result is `a`, otherwise `b`. `max = (p > q) ? p : q;` picks the larger number. It is the only C operator with three operands.

The **comma operator** evaluates its left operand, throws the result away, then evaluates the right operand, and that becomes the value. So `x = (1, 2, 3);` sets `x` to 3. But without brackets, `x = 1, 2, 3;` sets `x` to **1**: assignment has higher precedence than the comma, so the line is read as `(x = 1), 2, 3;`. The comma is most often seen in `for` loops: `for (i = 0, j = 10; i < j; i++, j--)`.

**`sizeof`** gives the size of a type or expression in bytes. It is worked out at compile time from the **type** alone, so the expression inside is **not evaluated**:

```c
int k = 10;
int s = sizeof(k++);
printf("%d %d", k, s);    // 10 4: k++ never ran
```

### Key points

- `a = b = c = 7` works because assignment is **right-to-left**.
- `x *= 2 + 3` is `x = x * 5`.
- Ternary `c ? a : b` is the only operator with **three** operands.
- `x = (1, 2, 3)` gives 3; `x = 1, 2, 3` gives 1.
- `sizeof` doesn't evaluate its operand: `sizeof(k++)` leaves `k` unchanged. `sizeof` is an operator, not a function.

## Precedence and associativity

### What happens

When an expression has several operators, **precedence** decides which one is applied first, just as × comes before + in arithmetic. In `2 + 3 * 4 - 6 / 2`, `*` and `/` come before `+` and `-`, so it is `2 + 12 - 3` = 11.

When two operators have the **same** precedence, **associativity** decides the order. Most binary operators are left-to-right: `10 - 4 - 2` is `(10 - 4) - 2` = 4, and `8 / 2 * 4` is `(8 / 2) * 4` = 16, not 1. `2 * 3 % 4` is `(2 * 3) % 4` = 2, because `*`, `/`, `%` share one level.

Three groups go right-to-left: the unary operators (`!`, `~`, `++`, `--`, unary `-`, `*`, `&`, casts, `sizeof`), the conditional `?:`, and assignment.

One surprising rule: the bitwise operators `&`, `^`, `|` have **lower** precedence than `==`. So `x & 1 == 0` is read as `x & (1 == 0)`, which is `x & 0`, which is always 0. Write `(x & 1) == 0`.

A useful way to remember the order of the main groups: **unary, arithmetic, shift, relational, equality, bitwise, logical, conditional, assignment, comma**.

### Key points

| Level (high to low) | Operators | Associativity |
|---|---|---|
| 1 | `()` `[]` `->` `.` postfix `++` `--` | left to right |
| 2 | unary `!` `~` `+` `-`, prefix `++` `--`, `*` (dereference), `&` (address), `(type)`, `sizeof` | **right to left** |
| 3 | `*` `/` `%` | left to right |
| 4 | `+` `-` | left to right |
| 5 | `<<` `>>` | left to right |
| 6 | `<` `<=` `>` `>=` | left to right |
| 7 | `==` `!=` | left to right |
| 8 | `&` | left to right |
| 9 | `^` | left to right |
| 10 | `\|` | left to right |
| 11 | `&&` | left to right |
| 12 | `\|\|` | left to right |
| 13 | `?:` | **right to left** |
| 14 | `=` `+=` `-=` and the other assignments | **right to left** |
| 15 | `,` | left to right |

- `&&` is higher than `||`: `1 || 0 && 0` is `1 || (0 && 0)` = 1; `1 && 0 || 1` = 1.
- `==` is higher than `&`: always bracket bit tests.
- When in doubt in real code, use brackets.

## Revision sheet

| Expression | Value |
|---|---|
| `-7 % 3` / `7 % -3` | −1 / 1 |
| `i = 5; j = i++ + 10;` | j = 15, i = 6 |
| `i = 5; j = ++i * 2;` | j = 12, i = 6 |
| `3 > 2 > 1` | 0 |
| `!5`, `!0` | 0, 1 |
| `a = 0; a && b++` | `b` unchanged |
| `5 & 3`, `5 \| 3`, `5 ^ 3`, `~5` | 1, 7, 6, −6 |
| `1 << 3`, `20 >> 2` | 8, 5 |
| `x = (1, 2, 3)` | 3 |
| `x = 1, 2, 3` | 1 |
| `sizeof(k++)` | `k` not changed |
| `2 + 3 * 4 - 6 / 2` | 11 |
| `8 / 2 * 4` | 16 |
| `x & 1 == 0` | `x & (1 == 0)` = 0 |
| `i = i++` | undefined behaviour |

## Self-check (without looking)

- [ ] What are `-17 % 5` and `17 % -5`?
- [ ] With `x = 3`, what are x and y after `y = x++ * 2;`? After `y = ++x * 2;`?
- [ ] Why is `3 > 2 > 1` false in C?
- [ ] With `a = 1, b = 5`, what is `b` after `if (a || b++)`?
- [ ] What is `~0`? What is `6 & 3`, `6 | 3`, `6 ^ 3`?
- [ ] What is the value of `x` after `x = 4, 5;`?
- [ ] Which operators are right-to-left associative?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) questions 28–40
- [ ] Written: [written-01](../written-01.md) Q3

---

[← Type Conversion](03-c-type-conversion.md) · [Index](../README.md) · [Control Flow →](05-c-control-flow.md)
