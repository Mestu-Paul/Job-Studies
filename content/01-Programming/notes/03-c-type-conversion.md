# 03. Type Conversion and Casting

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## Integer division

### What happens

Most "find the output" traps in C come from one rule: **when both operands of `/` are integers, the result is an integer**, and the fractional part is thrown away (cut toward zero, not rounded). So `7 / 2` is `3`, not 3.5, and `1 / 2` is `0`.

Now look at this line:

```c
float f = 7 / 2;
printf("%f", f);    // 3.000000
```

It is tempting to think that because `f` is a `float`, the answer is 3.5. But C works out the right-hand side **first**, on its own, without looking at where the result will go. `7` and `2` are both `int`, so `7 / 2` is the integer `3`. Only then is `3` stored into the float, becoming `3.000000`. The fractional part was already lost before the float got involved.

To get 3.5, at least one operand must be a floating type **before** the division happens: `7 / 2.0`, `7.0 / 2`, or `(float)7 / 2` all give 3.5.

The order of operations matters in a longer expression. In `5 / 2 * 2.0`, the operators `/` and `*` have the same precedence and run left to right. So `5 / 2` happens first, as integers, giving 2, and then `2 * 2.0` gives `4.0`, not 5.0.

### Key points

- int / int = int, cut toward zero: `7 / 2` = 3, `-7 / 2` = −3, `1 / 2` = 0.
- The right side is evaluated **before** assignment: `float f = 7 / 2;` gives 3.0.
- Make one operand floating first: `7 / 2.0` = 3.5.
- `5 / 2 * 2.0` = 4.0, because `5 / 2` is done first as integers.
- `1 / 2 + 1.0 / 2` = 0 + 0.5 = 0.5.

## Implicit conversion (automatic)

### What happens

When an operator gets two operands of different types, C first converts them to **one common type**, and then does the operation in that type. This happens automatically and is called **implicit conversion** (or **coercion**). The rule is simple: the "smaller" type is converted up to the "bigger" one, so no information is lost in the calculation.

Take `int a = 7; double b = 2.0;` and the expression `a / b`. The operands are an `int` and a `double`. C converts `a` to the double `7.0`, then divides `7.0 / 2.0` = `3.5`. The result has type `double`.

There's an extra step for small types. Before any arithmetic, a `char` or `short` is always converted to **`int`**. This is called **integer promotion**. It's why `'A' + 'B'` gives the int `131` (65 + 66), and why `sizeof(s + s)` is 4 even when `s` is a 2-byte `short`: the sum is an `int`.

The ranking used, from lowest to highest, is:

`char`, `short` (both promoted to `int` first), then `int`, `unsigned int`, `long`, `unsigned long`, `long long`, `float`, `double`, `long double`.

Conversion also happens in **assignment**, and there it can go **down** and lose information. The value is converted to the type of the variable on the left:
- `int i = 3.7;` stores **3**. The fraction is cut off (toward zero; there's no rounding).
- `char ch = 300;` keeps only the low 8 bits. 300 in binary is `1 0010 1100`; the low 8 bits are `0010 1100` = **44**.
- `float x = 0.1;` stores the double 0.1 in a float, which keeps fewer digits.

Converting down is called **narrowing** (or demotion), and the compiler may warn about it but still compiles it.

### Key points

- Mixed types: the lower type is converted to the higher type, then the operation runs in the higher type.
- **Integer promotion:** `char` and `short` become `int` in any expression. `'A' + 1` is the int 66; `char c = 'A' + 1;` stores `'B'`.
- Order: int < unsigned int < long < unsigned long < long long < float < double < long double.
- Assignment converts to the left side's type. `int i = 3.7;` gives 3; `int i = -3.7;` gives −3.
- Narrowing (`double` to `int`, `int` to `char`) can lose data; it is legal but may give a warning.

## The signed–unsigned trap

### What happens

What does this print?

```c
if (-1 < 1u)
    printf("yes");
else
    printf("no");
```

It prints **`no`**, which surprises nearly everyone. `1u` is an `unsigned int`. The other operand, `-1`, is a signed `int`. By the conversion rule, when a signed int meets an unsigned int of the same size, the **signed one is converted to unsigned**. The bit pattern of −1 (all 32 bits set to 1) read as an unsigned number is 4,294,967,295. So the comparison is really `4294967295 < 1`, which is false.

The same thing happens with `sizeof`, which returns an unsigned type (`size_t`). `if (-1 < sizeof(int))` is also false.

### Key points

- signed `int` vs `unsigned int`: the signed value is converted to unsigned.
- −1 becomes `UINT_MAX` (4294967295), so `-1 < 1u` is **false**, and `-1 > 1u` is true.
- `sizeof` gives an unsigned value, so comparing it with a negative number has the same trap.

## Explicit conversion (casting)

### What happens

You can force a conversion by writing the type in brackets before a value. This is a **cast**:

```c
int total = 7, count = 2;
float avg1 = (float)total / count;     // 3.5
float avg2 = (float)(total / count);   // 3.0
```

In `avg1`, the cast applies only to `total`, because a cast binds more tightly than `/`. `total` becomes `7.0f`, then `count` is converted to float by the usual rule, and `7.0 / 2.0` is 3.5.

In `avg2`, the brackets make the integer division happen first: `7 / 2` is 3. Then the 3 is cast to `3.0`. The cast came too late to help.

Casting a floating value to an integer cuts off the fraction toward zero: `(int)3.99` is 3, and `(int)-3.99` is −3. To round instead, add 0.5 before casting (for positive numbers): `(int)(3.99 + 0.5)` is 4. The function `round()` from `<math.h>` does it for any sign.

### Key points

- Cast syntax: `(type) expression`. It has higher precedence than `*`, `/`, `+`.
- `(float)a / b` converts `a` before dividing; `(float)(a / b)` divides as integers first.
- `(int)3.99` = 3; `(int)-3.99` = −3 (cut toward zero).
- Rounding a positive value: `(int)(x + 0.5)`.

## Comparing floating-point numbers

### What happens

Computers store `float` and `double` in **binary**, and most decimal fractions can't be written exactly in binary, just as 1/3 can't be written exactly in decimal (0.3333...). So `0.1` is stored as a value very slightly different from 0.1.

That causes two traps. First, `0.1 + 0.2 == 0.3` is **false**, because the tiny errors in 0.1 and 0.2 add up to a sum that is not exactly the stored 0.3.

Second:

```c
float x = 0.1;
if (x == 0.1) printf("equal"); else printf("not equal");
```

prints **`not equal`**. `x` is a float, so it holds 0.1 rounded to about 7 digits. The literal `0.1` in the `if` is a double, rounded to about 16 digits. To compare them, `x` is converted to double, but the digits it lost can't come back, so the two values differ. With a number that binary stores **exactly**, like 0.5, 0.25 or 0.75 (sums of powers of ½), the same test prints `equal`.

The safe way to compare floating values is to check that they are **close enough**: `fabs(a - b) < 0.000001`.

### Key points

- 0.1, 0.2, 0.3 can't be stored exactly in binary. `0.1 + 0.2 == 0.3` is false.
- `float x = 0.1; x == 0.1` is **false** (float vs double precision). `float x = 0.5; x == 0.5` is **true**.
- Compare floating values with a tolerance: `fabs(a - b) < 1e-6`.
- Never use `==` on floats in a loop condition: `for (x = 0; x != 1.0; x += 0.1)` may never stop.

## Revision sheet

| Expression | Result |
|---|---|
| `7 / 2` | 3 |
| `-7 / 2` | −3 |
| `7 / 2.0` | 3.5 |
| `float f = 7 / 2;` | 3.0 |
| `5 / 2 * 2.0` | 4.0 |
| `(float)7 / 2` | 3.5 |
| `(float)(7 / 2)` | 3.0 |
| `int i = 3.7;` | 3 |
| `(int)-3.99` | −3 |
| `char c = 300;` | 44 |
| `'A' + 'B'` | 131 (int) |
| `-1 < 1u` | false (0) |
| `0.1 + 0.2 == 0.3` | false |
| `float x = 0.1; x == 0.1` | false |
| `float x = 0.5; x == 0.5` | true |

## Self-check (without looking)

- [ ] Why does `float f = 9 / 2;` store 4.0, and how do you fix it?
- [ ] What is integer promotion? What is the type of `'a' + 1`?
- [ ] Why is `-1 < 1u` false?
- [ ] What is the difference between `(double)a / b` and `(double)(a / b)`?
- [ ] Why should you not compare floats with `==`?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) questions 21–27
- [ ] Written: [written-01](../written-01.md) Q2

---

[← Data Types and Constants](02-c-data-types.md) · [Index](../README.md) · [Operators and Precedence →](04-c-operators.md)
