# 11. Preprocessor, Macros and Command-Line Arguments

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## What the preprocessor does

### What happens

Before the compiler sees your code, the **preprocessor** runs over it (note 01, the first build stage). It only looks at lines that start with **`#`**, called **directives**, and it works purely on **text**: it pastes files in, replaces names with text, and drops code that shouldn't be compiled. It knows nothing about C types or syntax. Directives don't end with a semicolon.

**`#include`** pastes the whole content of another file in place of the line. The two forms differ in where the file is looked for:
- `#include <stdio.h>` with angle brackets searches the **system (standard library) directories**. Use it for standard headers.
- `#include "bank.h"` with double quotes searches the **current directory first** (the folder of the file being compiled), then the system directories. Use it for your own headers.

If a header is included twice (directly, or through another header), its declarations appear twice, which can cause "redefinition" errors. An **include guard** prevents that:

```c
#ifndef BANK_H
#define BANK_H
/* declarations */
#endif
```

The first time, `BANK_H` isn't defined, so the content is kept and `BANK_H` gets defined. The second time, `#ifndef BANK_H` is false, and the whole content is skipped. `#pragma once` at the top of a header does the same in most compilers, though it is not standard C.

### Key points

- Directives start with `#`, have no `;`, and are handled **before** compilation.
- `#include <file>`: system directories. `#include "file"`: current directory first, then system.
- Include guard: `#ifndef X` / `#define X` / `#endif` stops a header being included twice. `#pragma once` is the non-standard shortcut.

## Macros and their traps

### What happens

**`#define`** creates a **macro**: a name that the preprocessor replaces with text everywhere it appears.

```c
#define PI 3.14
area = PI * r * r;      // becomes: area = 3.14 * r * r;
```

That's an **object-like macro**. A **function-like macro** takes arguments:

```c
#define SQ(x) x*x
```

It looks like a function, but it isn't. The preprocessor just **copies the argument text** into the replacement, without working anything out. That creates the classic trap:

```c
printf("%d", SQ(2+3));
```

You expect 25. The preprocessor replaces `x` with the text `2+3`, giving `2+3*2+3`. Now the compiler applies normal precedence: `3*2` first, so `2 + 6 + 3` = **11**.

The fix is to put brackets around **every parameter** and around the **whole body**:

```c
#define SQ(x) ((x)*(x))
SQ(2+3)   // ((2+3)*(2+3)) = 25
```

Why the outer brackets? Without them, `10 / SQ(2)` with `#define SQ(x) (x)*(x)` becomes `10 / (2)*(2)`, which is `(10 / 2) * 2` = **10**, not 10 / 4. The same thing happens with `#define ADD(a,b) a+b`: `ADD(2,3)*2` becomes `2+3*2` = **8**, not 10.

Even with full brackets, one trap remains: an argument with a **side effect** is evaluated **as many times as it appears** in the body. `SQ(i++)` becomes `((i++)*(i++))`, which increments `i` twice in one expression, which is undefined behaviour. A real function would evaluate `i++` once. Likewise, `MAX(a++, b)` with `#define MAX(a,b) ((a)>(b)?(a):(b))` may increment `a` twice.

Two special operators work only inside macros. **`#`** (stringizing) turns an argument into a string literal: with `#define STR(x) #x`, `STR(Bank)` becomes `"Bank"`. **`##`** (token pasting) glues two pieces into one name: with `#define CAT(a,b) a##b`, `CAT(var,1)` becomes `var1`.

**Macro vs function:** a macro has no function-call overhead (the code is pasted in place), so it can be slightly faster, and it works for any type. But it has no type checking, its arguments can be evaluated more than once, it makes the program bigger when used often, and it's harder to debug because the compiler only sees the expanded text. C99's `inline` functions give the speed with the safety of a function.

`#undef NAME` removes a macro definition.

### Key points

- `#define NAME text`: pure **text replacement** before compilation; no type checking; no `;` (a `;` would be pasted in too).
- `#define SQ(x) x*x`: `SQ(2+3)` = **11**; `10/SQ(2)` = 10.
- Safe form: brackets around each parameter **and** the whole body: `((x)*(x))`.
- Side effects in arguments run more than once: `SQ(i++)` is undefined behaviour.
- `#` makes a string (`STR(Bank)` gives `"Bank"`); `##` joins tokens (`CAT(var,1)` gives `var1`).
- Macro: faster call, no type check, code grows, risky arguments. Function: type-checked, evaluated once, call overhead.

## Conditional compilation and predefined macros

### What happens

Directives can also decide which parts of the code are compiled at all. This is **conditional compilation**:

```c
#define DEBUG

#ifdef DEBUG
    printf("balance = %d\n", balance);   // compiled only when DEBUG is defined
#endif
```

`#ifdef NAME` keeps the code if the macro `NAME` is defined; `#ifndef NAME` keeps it if it is **not** defined. `#if expression` keeps it if a constant expression is non-zero, with `#elif` and `#else` for other branches, and `#endif` closing the block. A quick way to disable a block of code, even one containing comments, is `#if 0 ... #endif`. Conditional compilation is used for debug output, and for code that differs between operating systems.

Other directives: `#error "message"` stops compilation with a message, and `#pragma` gives compiler-specific instructions (such as `#pragma pack(1)` or `#pragma once`).

The preprocessor also defines some **predefined macros**: `__LINE__` (the current line number), `__FILE__` (the current file name), `__DATE__` and `__TIME__` (when it was compiled) and `__STDC__` (1 for a standard-conforming compiler). They are often used in error messages: `printf("error at line %d", __LINE__);`.

### Key points

- `#ifdef`, `#ifndef`, `#if`, `#elif`, `#else`, `#endif`: include or skip code before compilation.
- `#if 0 ... #endif` disables a block.
- `#undef` removes a macro; `#error` stops compilation; `#pragma` = compiler-specific.
- Predefined: `__LINE__`, `__FILE__`, `__DATE__`, `__TIME__`, `__STDC__`.

## Command-line arguments

### What happens

A program can receive values typed after its name when it is started. If you run

```
./prog Dhaka Bank
```

then `main` can receive them through two parameters:

```c
int main(int argc, char *argv[]) {
    printf("%d %s %s", argc, argv[0], argv[2]);
    return 0;
}
```

**`argc`** (argument count) is the number of words on the command line, **including the program's name**: here 3. **`argv`** (argument vector) is an array of strings: `argv[0]` is the program name (`./prog`), `argv[1]` is `"Dhaka"`, `argv[2]` is `"Bank"`, and `argv[argc]` is always `NULL`. So the output is `3 ./prog Bank`.

All arguments arrive as **strings**, even numbers. To use `./prog 500` as a number, convert it with `atoi(argv[1])` (string to int) or `atof` (string to double), both from `<stdlib.h>`.

### Key points

- `int main(int argc, char *argv[])` (also written `char **argv`).
- `argc` counts the program name too: `./prog a b` gives argc = **3**.
- `argv[0]` = program name; `argv[argc]` = NULL.
- Arguments are strings; convert with `atoi`, `atof`.

## Revision sheet

| Item | Fact |
|---|---|
| Preprocessor runs | before compilation; text only |
| `<file>` vs `"file"` | system dirs vs current dir first |
| Include guard | `#ifndef` / `#define` / `#endif` |
| `#define SQ(x) x*x`, `SQ(2+3)` | 11 |
| `SQ(x) ((x)*(x))`, `SQ(2+3)` | 25 |
| `#define ADD(a,b) a+b`, `ADD(2,3)*2` | 8 |
| `SQ(i++)` | undefined behaviour (i++ twice) |
| `#x` / `a##b` | stringize / token paste |
| Macro vs function | no type check, faster, bigger code |
| `#if 0` | disables code |
| `__LINE__`, `__FILE__` | line number, file name |
| `./prog a b`: argc | 3 |
| `argv[0]` | program name |

## Self-check (without looking)

- [ ] What is printed by `#define CUBE(x) x*x*x` with `CUBE(1+1)`?
- [ ] Why does a safe macro need brackets around the whole body as well as each parameter?
- [ ] Give two advantages and two disadvantages of a macro compared with a function.
- [ ] What does an include guard prevent?
- [ ] Running `./bank 100 200`, what are `argc` and `argv[1]`?

## Practice

- [ ] MCQ: [set 4](../mcq-04.md) questions 1–10
- [ ] Written: [written-01](../written-01.md) Q15

---

[← Dynamic Memory and Files](10-c-dynamic-memory-files.md) · [Index](../README.md) · [Output Tracing and Final Revision →](12-c-output-tracing-revision.md)
