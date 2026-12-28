# 06. Functions, Recursion, Scope and Storage Classes

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## Declaring, defining and calling a function

### What happens

A **function** is a named block of code that does one job. It can take inputs (**parameters**) and give back one value (the **return value**):

```c
int square(int n);          // declaration (prototype)

int main(void) {
    int s = square(4);      // call: 4 is the argument
    printf("%d", s);        // 16
    return 0;
}

int square(int n) {         // definition
    return n * n;
}
```

The first line is a **declaration**, also called a **prototype**. It tells the compiler the function's name, its return type and the types of its parameters, ending with a semicolon. The compiler reads a file from top to bottom, so when it reaches the call `square(4)` in `main`, it must already know what `square` looks like. The prototype gives it that, even though the body comes later.

The last part is the **definition**: the same header plus the body in braces. A function can be declared many times but defined only **once**.

In the call `square(4)`, the 4 is an **argument** (the **actual parameter**); inside the function, `n` is the **parameter** (the **formal parameter**). `return n * n;` ends the function and hands 16 back to the caller, where it replaces the call. A function that returns nothing has the return type `void` and can use a plain `return;` or just reach its closing brace. A function returns **at most one value**; to give back more, it uses pointers (next section) or a struct.

What happens in memory during a call: each call gets a fresh **stack frame** (activation record) on the **call stack**, holding its parameters, its local variables and the address to return to. When the function returns, its frame is removed, and its local variables are gone.

### Key points

- **Prototype** (declaration): `int square(int n);` gives name, return type, parameter types; ends with `;`. Parameter names are optional in it: `int square(int);`.
- **Definition**: header + body. Only one definition per function.
- Argument = actual parameter (in the call). Parameter = formal parameter (in the definition).
- `return` gives back **one** value and ends the function. `void` function = no value.
- Each call gets its own stack frame; locals disappear when the function returns.
- C has **no function overloading**: two functions can't share a name. (C++ allows it.)
- Library functions come from headers: `sqrt`, `pow` (`<math.h>`); `strlen` (`<string.h>`); `abs`, `rand`, `exit` (`<stdlib.h>`); `toupper`, `isdigit` (`<ctype.h>`).

## Call by value and call by address

### What happens

C passes arguments **by value**: the function receives a **copy** of each argument's value. Whatever it does to its parameter changes only the copy. That's why this swap function fails:

```c
void swap(int a, int b) {
    int t = a; a = b; b = t;
}

int x = 1, y = 2;
swap(x, y);
printf("%d %d", x, y);   // 1 2: unchanged
```

When `swap(x, y)` is called, new variables `a` and `b` are created in swap's stack frame, holding copies of 1 and 2. The function swaps `a` and `b`, then returns, and its frame (with the swapped copies) is thrown away. `x` and `y` were never touched.

To let a function change the caller's variables, pass their **addresses** instead, and work through pointers (note 08):

```c
void swap(int *a, int *b) {
    int t = *a; *a = *b; *b = t;
}

swap(&x, &y);
printf("%d %d", x, y);   // 2 1
```

Now `a` holds the address of `x`, and `*a` means "the variable at that address", which is `x` itself. So `*a = *b` writes into `x` directly. This is called **call by address** (or call by reference, by pointer). Strictly, C still passes the address by value, but the effect is that the caller's variables change. Arrays always behave this way, because an array argument is passed as the address of its first element (note 07).

### Key points

- C is **call by value**: the function gets a copy, so the caller's variable doesn't change.
- The broken `swap(int a, int b)` leaves the caller's values unchanged.
- **Call by address:** pass `&x`, receive `int *p`, change `*p`. This changes the caller's variable.
- Arrays are passed as a pointer to the first element, so a function **can** change the caller's array elements.
- C++ adds true references: `void swap(int &a, int &b)`.

## Recursion

### What happens

A function that calls **itself** is **recursive**. Every recursive function needs two parts: a **base case** that stops the recursion, and a **recursive case** that calls the function on a smaller problem, moving toward the base case. Without a base case, the calls go on until the stack runs out of space, a **stack overflow**, and the program crashes.

Factorial is the standard example: 5! = 5 × 4!, and 1! = 1.

```c
int fact(int n) {
    if (n <= 1) return 1;          // base case
    return n * fact(n - 1);        // recursive case
}
```

`fact(3)` can't finish until it knows `fact(2)`, which waits for `fact(1)`. `fact(1)` returns 1 at once. Then the waiting calls finish in reverse order: `fact(2)` returns 2 × 1 = 2, and `fact(3)` returns 3 × 2 = 6. Each waiting call is a separate stack frame with its own `n`.

The most important skill for output questions is seeing **when** a print happens: before the recursive call, or after it.

```c
void down(int n) { if (n == 0) return; printf("%d ", n); down(n - 1); }
void up(int n)   { if (n == 0) return; up(n - 1); printf("%d ", n); }
```

`down(3)` prints 3 before calling `down(2)`, which prints 2 before calling `down(1)`, and so on: `3 2 1`. The prints happen **on the way down**.

`up(3)` calls `up(2)` first, which calls `up(1)`, which calls `up(0)`, which returns at once. Only then does `up(1)` print 1, return, and `up(2)` prints 2, and finally `up(3)` prints 3: `1 2 3`. The prints happen **on the way back up**, in reverse order.

A function with a print before and after the call prints both: `both(3)` gives `3 2 1 1 2 3`.

The same idea prints a number in binary: `void bin(int n) { if (n > 1) bin(n / 2); printf("%d", n % 2); }`. The recursion goes down to the highest bit first, and the prints happen on the way back, so `bin(10)` prints `1010`.

Some recursive functions call themselves **twice**, like Fibonacci: `fib(n) = fib(n-1) + fib(n-2)`, with `fib(0) = 0` and `fib(1) = 1`. Each call branches into two, so the number of calls grows very fast: `fib(5)` returns 5 but makes **15 calls** in total, because the same small values are recalculated again and again. That is why recursive Fibonacci is slow, about O(2ⁿ), and a loop is better.

Recursion versus iteration: any recursive function can be written with a loop. Recursion is shorter for problems that are naturally recursive (trees, Tower of Hanoi, divide and conquer), but every call costs a stack frame, so it uses more memory and is usually slower.

### Key points

- Recursion needs a **base case** (stop) and a recursive case (smaller problem). No base case: **stack overflow**.
- Print **before** the call: printed in calling order (`3 2 1`). Print **after** the call: reverse order (`1 2 3`).
- `fact(5)` = 120. `fib(5)` = 5 with 15 calls; recursive Fibonacci is O(2ⁿ).
- Sum of digits: `n % 10 + sum(n / 10)`, `sum(1234)` = 10.
- Each recursive call has its own copy of the local variables, on the stack.
- **Tail recursion:** the recursive call is the very last action. **Direct** recursion: f calls f. **Indirect** recursion: f calls g, g calls f.
- Tower of Hanoi with n disks needs **2ⁿ − 1** moves.

## Scope and storage classes

### What happens

Every variable has a **scope** (where in the code its name can be used) and a **lifetime** (how long its memory exists while the program runs).

A variable declared **inside** a block `{ }` is **local**: its name works only inside that block, and its memory is created when the block starts and destroyed when it ends. A variable declared **outside** every function is **global**: every function in the file below it can use it, and it lives for the whole run of the program.

If an inner block declares a variable with the same name as an outer one, the inner one **hides** (shadows) the outer one inside that block:

```c
int g = 10;                       // global
int f(void) {
    int g = 20;                   // hides the global inside f
    { int g = 30; printf("%d ", g); }   // prints 30
    return g;                     // the 20
}
```

Inside the inner block, `g` is 30. Back in `f`, it's 20. Outside `f`, the global is still 10.

C's **storage classes** set scope, lifetime and the starting value:

**`auto`** is the default for local variables, so the word is almost never written. Created when the block starts, destroyed at its end, starts with **garbage**.

**`register`** is a hint asking the compiler to keep a local variable in a CPU register for speed. The compiler may ignore it. Because a register has no memory address, you **can't take the address** of a register variable: `&x` is a compile error.

**`static`** on a local variable changes its lifetime: the variable is created **once**, before the program starts, starts at **0** (or its given value), and **keeps its value between calls**. Its scope is still only its block.

```c
void counter(void) {
    static int c = 0;   // initialised once
    int a = 0;          // initialised on every call
    c++; a++;
    printf("%d %d\n", c, a);
}
```

Calling `counter()` three times prints `1 1`, `2 1`, `3 1`. `a` is a new variable each call, so it's always 1. `c` is the same variable every time, so it counts up. The line `static int c = 0;` is not run again on each call; the initialization happens once.

`static` on a **global** variable or a function means something different: it limits the name to **this source file** (internal linkage), so other files of the program can't see it.

**`extern`** **declares** a global variable that is **defined in another file** (or later in the same file). `extern int total;` creates no memory; it only says "a global `int total` exists somewhere; the linker will find it". The definition `int total = 0;` must appear exactly once in the program.

### Key points

| Storage class | Where stored | Default value | Scope | Lifetime |
|---|---|---|---|---|
| `auto` (default for locals) | stack | **garbage** | block | until the block ends |
| `register` | CPU register (if possible) | garbage | block | until the block ends |
| `static` local | data segment | **0** | block | **whole program**; keeps value between calls |
| `static` global / function | data segment | 0 | **this file only** | whole program |
| `extern` | data segment | 0 | all files | whole program; only declares, defines nothing |
| global (no keyword) | data segment | 0 | the file, and other files through `extern` | whole program |

- Inner variable with the same name **hides** the outer one in its block.
- `static int c = 0;` inside a function is initialised **once**; `c` keeps counting across calls.
- `register` variable: **no `&`**.
- `extern` = declaration only, no memory.
- Static and global variables are initialised to 0 automatically; locals are not.

## Revision sheet

| Item | Fact |
|---|---|
| Prototype | `int f(int);` before the call |
| Definitions per function | exactly one |
| Overloading in C | not allowed |
| Default passing | by value (a copy) |
| Swap that works | `void swap(int *a, int *b)`, called as `swap(&x, &y)` |
| Recursion without a base case | stack overflow |
| Print before / after the call | 3 2 1 / 1 2 3 |
| `fib(5)` calls | 15 |
| Hanoi moves | 2ⁿ − 1 |
| Default storage class of a local | `auto` |
| Static local | initialised once, keeps value, default 0 |
| Static global | visible in this file only |
| `extern` | declares a variable defined elsewhere |
| `&` of register variable | compile error |

## Self-check (without looking)

- [ ] What is the difference between a declaration and a definition?
- [ ] Why doesn't `swap(int a, int b)` work, and how do you fix it?
- [ ] What does `void f(int n) { if (n > 0) { f(n - 1); printf("%d", n); } }` print for `f(4)`?
- [ ] What happens to a recursive function with no base case?
- [ ] What does a `static` local variable print if a function increments it on each of three calls?
- [ ] What does `extern int x;` do in memory?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) questions 13–24
- [ ] Written: [written-01](../written-01.md) Q6, Q7

---

[← Control Flow](05-c-control-flow.md) · [Index](../README.md) · [Arrays and Strings →](07-c-arrays-strings.md)
