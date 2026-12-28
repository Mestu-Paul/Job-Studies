# 01. How a C Program Is Built and Run

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## The structure of a C program

### What happens

Here is the smallest useful C program:

```c
#include <stdio.h>

int main(void) {
    printf("Hello, Bank\n");
    return 0;
}
```

Read it line by line.

The first line, `#include <stdio.h>`, is not a C statement. Any line that starts with `#` is an instruction to the **preprocessor**, a tool that runs before the real compiler (note 11). This one tells it to paste in the contents of the file `stdio.h`, the **header file** for standard input and output. That file **declares** `printf`: it tells the compiler that a function named `printf` exists and what arguments it takes. Without the declaration, the compiler would not know what `printf` is.

Next comes `int main(void)`. Every C program starts running at the function called **`main`**, and a program must have exactly one. The word `int` before it means `main` gives back a whole number when it finishes. `void` inside the brackets means it takes no arguments. (A second form, `int main(int argc, char *argv[])`, receives command-line arguments, note 11.)

The body of the function is between the braces `{ }`. Each **statement** inside ends with a **semicolon** `;`. Forgetting one is the most common compile error.

`printf("Hello, Bank\n");` calls the library function `printf` to print text. The `\n` is an **escape sequence** for a newline, so the cursor moves to the next line after printing.

`return 0;` ends `main` and hands the value 0 back to the operating system. By convention, **0 means the program succeeded**, and any other value means some kind of failure. (Since C99, if `main` reaches its closing brace without a `return`, it returns 0 automatically.)

Comments are ignored by the compiler. C has two kinds: `/* ... */`, which can cover several lines, and `// ...`, which runs to the end of the line and was added in C99. Comments can't be nested: the first `*/` ends a `/*` comment.

### Key points

- `#include` is a **preprocessor directive**, not a statement, so it has no semicolon.
- Header file (`.h`) = declarations. `stdio.h` declares `printf`, `scanf`; `math.h` declares `sqrt`, `pow`; `string.h` declares `strlen`, `strcpy`; `stdlib.h` declares `malloc`, `exit`.
- Execution starts at **`main`**. Exactly one `main` per program.
- `return 0` from `main` = success.
- Every statement ends with `;`. C is **case-sensitive**: `Main` is not `main`, `Printf` is not `printf`.
- Comments: `/* */` (multi-line, can't be nested) and `//` (C99).
- Escape sequences: `\n` newline, `\t` tab, `\\` backslash, `\"` double quote, `\'` single quote, `\0` null character, `\a` bell, `\b` backspace, `\r` carriage return.

## From source code to a running program

### What happens

You write the program in a text file, `bank.c`. The computer's CPU can't run text; it runs **machine code**, the binary instructions of that CPU. The command `gcc bank.c -o bank` turns one into the other, and it does it in four stages. (`gcc` and `clang` are the common C compilers. `-o bank` names the output file; without it, the output is called `a.out` on Linux/macOS or `a.exe` on Windows.)

1. **Preprocessing.** The preprocessor reads every `#` line. It pastes in the header files named by `#include`, replaces each macro name with its text (`#define`), keeps or drops code under `#if`/`#ifdef`, and removes the comments. The result is still C, just longer and with no `#` lines left. (`gcc -E` stops here; the output is often saved as `bank.i`.)
2. **Compilation.** The compiler proper checks the C code against the language rules and translates it into **assembly language** for the target CPU. This is where **syntax errors** and type errors are caught. (`gcc -S` stops here and writes `bank.s`.)
3. **Assembly.** The **assembler** turns the assembly into machine code and writes an **object file**, `bank.o` (`bank.obj` on Windows). The object file is machine code, but it isn't runnable yet: the code for `printf` isn't in it, only a note saying "call `printf`, address unknown". (`gcc -c` stops here.)
4. **Linking.** The **linker** combines your object file with the other object files of the program and the **library** code it uses, here the C standard library that contains `printf`. It fills in every unknown address and writes the **executable file**, `bank`.

Then you run it with `./bank`. The **loader**, part of the operating system, copies the executable from disk into memory, sets up its stack, and starts it. A small piece of start-up code runs first and then calls `main`.

Linking comes in two kinds. In **static linking**, the library code is copied into the executable, so the file is bigger but needs nothing else to run. In **dynamic linking**, the executable only records which shared library it needs (a `.so` file on Linux, a `.dll` on Windows), and that library is connected when the program is loaded or run. Many programs can then share one copy of the library in memory.

### Key points

- Order: **preprocessor, compiler, assembler, linker, loader**. Files: `.c`, then `.i`, `.s`, `.o`/`.obj`, then the executable (`a.out` / `.exe`).
- Preprocessor: handles `#include`, `#define`, `#if`; removes comments.
- Compiler: C to assembly; finds syntax and type errors.
- Assembler: assembly to machine code (object file).
- Linker: joins object files and libraries into one executable; resolves function addresses.
- Loader (part of the OS): puts the executable into memory and starts it.
- Static linking copies library code into the executable; dynamic linking uses a shared library (`.so`, `.dll`) at load or run time.

## Compiler, interpreter and other translators

### What happens

A **translator** turns code written by people into something the machine can run. C uses a **compiler**: it translates the **whole program** before anything runs. If there is a syntax error anywhere in the file, nothing runs at all, and the compiler lists the errors. Once compiled, the executable runs directly on the CPU with no translator present, so it's fast, and it can be run again and again without compiling again.

An **interpreter** works differently. It reads the program one statement at a time, translates that statement and runs it immediately, then moves to the next. If line 50 has an error, lines 1 to 49 have already run before the program stops. The interpreter has to be present every time the program runs, and the program runs slower because translation happens during the run. Python and JavaScript are the usual examples.

Java is in the middle. The Java compiler (`javac`) turns source code into **bytecode**, which isn't machine code for any real CPU. The Java Virtual Machine then runs that bytecode, interpreting it and compiling the busiest parts to machine code while the program runs (**JIT**, just-in-time compilation). C# works the same way with the .NET runtime.

### Key points

| | Compiler | Interpreter |
|---|---|---|
| Translates | whole program first | one statement at a time, while running |
| Errors | all reported after the full scan; nothing runs | program stops at the first error, after running the lines before it |
| Speed of execution | fast | slower |
| Output | a separate executable file | no executable file |
| Needed at run time | no | yes |
| Examples | C, C++, Go, Rust | Python, JavaScript, PHP, Ruby |

- **Hybrid:** Java and C# compile to bytecode, then a virtual machine interprets or JIT-compiles it.
- **Assembler:** assembly language to machine code. **Linker:** joins object files. **Loader:** loads into memory.
- **Cross-compiler:** compiles on one machine for a different kind of machine (for example, on a PC for a mobile chip).

## Kinds of errors

### What happens

A program can fail at four different moments, and exams ask which kind a given mistake is.

A **compile-time error** is found by the compiler while translating. A missing semicolon, an unclosed bracket, using a variable that was never declared, or calling a function the compiler has never heard of are all compile-time errors. No executable is produced.

A **linker error** happens when every file compiles but the pieces don't fit together. If you declare `int total(void);` and call it, but never write its body, each file compiles fine, and then the linker can't find `total` anywhere and reports an **undefined reference**. A program with **no `main` at all** also fails here, because the start-up code can't find `main` to call.

A **run-time error** happens while the program is running. Dividing an integer by zero, or reading memory through a bad pointer (which usually ends with a **segmentation fault**), stops the program in the middle of its run.

A **logical error** is the worst kind: the program compiles, links and runs without complaint, but gives the wrong answer, because the idea in the code is wrong. Writing `area = 2 * r` instead of `area = 3.1416 * r * r` is a logical error. No tool reports it; only testing finds it.

A **warning** is not an error. The program still compiles, but the compiler thinks something looks suspicious, such as `if (x = 5)` where `==` was probably meant.

### Key points

- Compile-time: syntax errors (missing `;`), undeclared variable, type mismatch.
- Link-time: function declared but never defined, **missing `main`**, missing library.
- Run-time: integer division by zero, segmentation fault, running out of memory.
- Logical: wrong output with no error message; found only by testing.
- A warning doesn't stop compilation.

## Facts about C itself

### What happens

C was created by **Dennis Ritchie** at **Bell Labs** in **1972**, to rewrite the **UNIX** operating system. It grew out of the language **B** (Ken Thompson), which in turn came from **BCPL**. The 1978 book by Kernighan and Ritchie, *The C Programming Language*, set the early informal standard, so that version is called **K&R C**. The first official standard was **ANSI C** (1989), also called **C89** or **C90**. Later versions are C99, C11, C17 and C23.

C is called a **middle-level language** because it has high-level features (functions, loops, data types) and also low-level access to memory (pointers, bitwise operations, direct addresses). That's why it is used for operating systems, device drivers, compilers and embedded systems. It is a **procedural** (structured) language: a program is a set of functions, and C has no classes or objects. C++ (Bjarne Stroustrup, 1983) added classes to C.

### Key points

- Dennis Ritchie, Bell Labs, 1972, for UNIX. B came before C; BCPL before B.
- Standards: K&R C (1978), ANSI C / C89 / C90, C99, C11, C17, C23.
- **32 keywords** in C89 (the usual exam answer). C99 added 5 (`inline`, `restrict`, `_Bool`, `_Complex`, `_Imaginary`), C11 added 7 more.
- Middle-level, procedural, structured, portable, case-sensitive, compiled.
- Source file `.c`, header file `.h`.

## Revision sheet

| Item | Fact |
|---|---|
| Program starts at | `main` (exactly one) |
| `return 0` from `main` | success |
| `#include` | preprocessor directive, no `;` |
| Build stages | preprocess → compile → assemble → link; then the loader runs it |
| Files | `.c` → `.i` → `.s` → `.o` → executable |
| Syntax error caught by | compiler |
| Undefined function body, missing `main` | linker error |
| Divide by zero, bad pointer | run-time error |
| Wrong answer, no message | logical error |
| Compiler vs interpreter | whole program first vs line by line |
| Java | bytecode + JVM (hybrid) |
| C created by | Dennis Ritchie, Bell Labs, 1972 |
| Keywords (C89) | 32 |
| `//` comments | added in C99 |

## Self-check (without looking)

- [ ] Name the four build stages in order and what each one produces.
- [ ] Why is an object file not yet runnable?
- [ ] A program has no `main`. Which stage reports the error?
- [ ] Give one example each of a compile-time, link-time, run-time and logical error.
- [ ] Why does a compiled C program run faster than an interpreted Python program?
- [ ] What does `return 0` from `main` tell the operating system?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) questions 1–8
- [ ] Written: [written-01](../written-01.md) Q1

---

[Index](../README.md) · [Data Types and Constants →](02-c-data-types.md)
