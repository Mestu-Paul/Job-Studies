# 05. Control Flow: if, switch and Loops

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## if and else

### What happens

`if (condition) statement` runs the statement only when the condition is true, and in C **true means any non-zero value**. So `if (5)` and `if (-1)` always run, and `if (0)` never does. An `else` part runs when the condition is false. To run several statements, group them in braces `{ }`; without braces, only the **one** statement right after the `if` belongs to it.

Three traps come up again and again.

**1. Assignment instead of comparison.** `if (x = 0)` does not compare. It **assigns** 0 to `x`, and the value of the assignment, 0, is used as the condition, so the `if` part never runs and `x` is now 0. Likewise `if (x = 5)` always runs. The comparison is `==`.

**2. A stray semicolon.** In

```c
if (x == 5);
{
    printf("always");
}
```

the `;` right after the condition is an **empty statement**, and that empty statement is the whole body of the `if`. The block in braces that follows is just an ordinary block, so it runs **every time**, whatever `x` is.

**3. The dangling else.** When `if` statements are nested without braces, which `if` does an `else` belong to?

```c
int x = 5;
if (x > 10)
    if (x > 20) printf("A");
else printf("B");
```

The indentation suggests the `else` belongs to the first `if`, so you might expect `B`. But C ignores indentation. The rule is: **an `else` belongs to the nearest `if` above it that has no `else` yet**, which is the inner `if (x > 20)`. So the outer `if (x > 10)` is false, its whole body (the inner `if` with its `else`) is skipped, and **nothing** is printed. Braces remove the problem.

### Key points

- Condition true = non-zero. `if (-1)` runs; `if (0)` doesn't.
- Without braces, only one statement belongs to the `if`.
- `if (x = 0)` assigns and is false; `if (x = 5)` assigns and is true.
- `if (cond);` has an empty body; the next block always runs.
- **Dangling else:** `else` pairs with the **nearest unmatched `if`**.
- `else if` chains test conditions top to bottom and run only the first one that is true.

## switch

### What happens

`switch` chooses among many cases by the value of one expression:

```c
int n = 2;
switch (n) {
    case 1: printf("one ");
    case 2: printf("two ");
    case 3: printf("three "); break;
    default: printf("other ");
}
```

C works out `n` (2) and **jumps** to the label `case 2:`. It prints `two `. Then, and this is the key point, it **keeps going** into the code of `case 3`, because a `case` label is only a place to jump to, not a wall. It prints `three `, then reaches `break`, which leaves the switch. The output is `two three `. Running on into the following cases is called **fall-through**. To run only one case, end every case with `break`.

`default:` runs when no case matches. It can be placed anywhere, even first, and the jump still goes to it only when nothing matches. But fall-through still applies from where you land:

```c
int n = 7;
switch (n) {
    default: printf("D ");
    case 1:  printf("one "); break;
    case 2:  printf("two ");
}
```

No case is 7, so C jumps to `default`, prints `D `, falls through into `case 1`, prints `one `, and stops at the `break`. Output: `D one `.

The rules for what can follow `case`:
- The `switch` expression must be an **integer type** (`int`, `char`, `short`, `long`, or an `enum`). A `float`, `double` or string is a compile error.
- Each `case` value must be a **constant** known at compile time (`case 5:`, `case 'A':`), not a variable.
- Two cases with the same value are a compile error.
- A `switch` can have no `default`; then, if nothing matches, nothing happens.

### Key points

- `switch` jumps to the matching `case` and **falls through** until `break` or the end.
- `default` runs only when no case matches; its position doesn't matter, but fall-through continues from it.
- Allowed: integer types and `char` (and `enum`). Not allowed: `float`, `double`, strings.
- Case labels must be **unique constants**. No ranges in standard C.
- `break` in a `switch` leaves the switch; `continue` in a switch applies to the surrounding loop.

## Loops: for, while and do-while

### What happens

All three loops repeat a block while a condition is true.

`while (condition) { body }` checks the condition **before** each run of the body. If the condition is false at the start, the body runs **zero** times. That's why it's called an **entry-controlled** loop.

`for (init; condition; update) { body }` is a `while` loop with its parts gathered in one line. It runs `init` once, then repeats: check `condition`; if true, run the body, then run `update`. Trace `for (i = 0; i < 3; i++) printf("%d ", i);`: i = 0, check 0 < 3, print 0, i becomes 1; check 1 < 3, print 1, i becomes 2; check 2 < 3, print 2, i becomes 3; check 3 < 3 is false, stop. It prints `0 1 2`, and **after the loop `i` is 3**. The body ran 3 times, but the condition was checked 4 times.

`do { body } while (condition);` checks the condition **after** the body. So the body always runs **at least once**, even when the condition is false from the start. It is an **exit-controlled** loop. Note the semicolon after `while (condition)`, which is required here and only here.

```c
int i = 10;
do { printf("do "); } while (i < 5);    // prints "do " once
```

Any part of a `for` can be left empty. `for (;;)` has no condition, which counts as true, so it's an **infinite loop**, the same as `while (1)`.

The stray semicolon trap works with loops too:

```c
for (i = 0; i < 5; i++);
printf("%d", i);
```

The `;` is the empty body, so the loop runs five times doing nothing, and then `printf` runs **once**, printing `5`.

Counting how many times a loop runs is a common question. For `for (i = a; i < b; i++)` it's b − a times; with `<=` it's b − a + 1. For a step of k, count the values: `for (i = 10; i > 0; i -= 3)` takes i = 10, 7, 4, 1, so **4** times. In **nested** loops, the inner loop runs completely for each run of the outer loop, so 3 outer runs × 4 inner runs = 12 runs of the inner body.

Pre- and post-increment in a `while` condition change the count:

- `i = 0; while (i++ < 3) printf("%d ", i);` compares 0, 1, 2 (true) and 3 (false), but prints the already-incremented value: `1 2 3`, and `i` ends at **4** (it was incremented even on the failing check).
- `i = 0; while (++i < 3) printf("%d ", i);` increments first: compares 1, 2 (true), 3 (false): prints `1 2`, and `i` ends at 3.

### Key points

| Loop | Checks condition | Minimum runs |
|---|---|---|
| `while` | before the body | 0 (entry-controlled) |
| `for` | before the body | 0 (entry-controlled) |
| `do ... while (c);` | after the body | **1** (exit-controlled) |

- `for (i = 0; i < n; i++)` runs n times; afterwards i = n.
- `for (;;)` and `while (1)` are infinite loops.
- `for (...);` with a semicolon: empty body; the next line runs once afterwards.
- Nested loops: total = outer count × inner count.
- `while (i++ < 3)` from 0 prints `1 2 3`, ends with i = 4.

## break, continue and goto

### What happens

**`break`** leaves the innermost loop (or `switch`) immediately. **`continue`** skips the rest of the current iteration and goes on to the next one. Trace:

```c
for (i = 1; i <= 10; i++) {
    if (i % 3 == 0) continue;
    if (i == 8) break;
    printf("%d ", i);
}
```

i = 1, 2 are printed. i = 3 is a multiple of 3, so `continue` skips the print. 4, 5 are printed. 6 is skipped. 7 is printed. At i = 8, `break` ends the loop. Output: `1 2 4 5 7`.

In a `for` loop, `continue` still runs the **update** part (`i++`) before the next check. In a `while` loop it jumps straight to the condition, so if the update is written **after** the `continue`, it gets skipped, and the loop can run forever:

```c
int k = 0;
while (k < 5) {
    if (k == 3) continue;   // k stays 3 forever: infinite loop
    k++;
}
```

Moving `k++` before the `if` fixes it.

In nested loops, `break` leaves only the **inner** loop; the outer loop carries on with its next iteration. To leave several loops at once, use a flag variable, a `return`, or `goto`.

**`goto label;`** jumps to `label:` elsewhere in the **same function**. It makes code hard to follow ("spaghetti code") and is avoided in structured programming; its one accepted use is jumping out of deeply nested loops or to clean-up code at the end of a function.

### Key points

- `break`: leaves the innermost loop or switch.
- `continue`: skips to the next iteration; in a `for`, the update still runs.
- `continue` before the update in a `while` can cause an infinite loop.
- `break` in a nested loop leaves only the inner loop.
- `goto` jumps only within the same function.
- `return` leaves the whole function; `exit(0)` (from `<stdlib.h>`) ends the whole program.

## Revision sheet

| Code | Result |
|---|---|
| `if (x = 0)` | false; x becomes 0 |
| `if (c); { ... }` | block always runs |
| Dangling else | belongs to nearest unmatched `if` |
| `switch` without `break` | falls through |
| `switch` on `float` / string | compile error |
| Duplicate `case` value | compile error |
| `do { } while (0);` | body runs once |
| `for (i = 0; i < 5; i++);` then print i | prints 5 once |
| `for (i = 10; i > 0; i -= 3)` | 4 times |
| 3 outer × 4 inner | 12 |
| `i = 0; while (i++ < 3)` | body 3 times, i ends at 4 |
| `continue` in `for` | update still runs |
| `break` in nested loop | inner loop only |
| `for (;;)` | infinite loop |

## Self-check (without looking)

- [ ] What does `if (a = b)` do, and when is it true?
- [ ] Explain the dangling-else rule with an example.
- [ ] What does a `switch` with no `break`s print when it matches the second of four cases?
- [ ] Which types can a `switch` expression have?
- [ ] Why does a `do-while` always run at least once?
- [ ] How many times does `for (i = 1; i <= 20; i += 4)` run?
- [ ] Why can `continue` cause an infinite `while` loop?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) questions 1–12
- [ ] Written: [written-01](../written-01.md) Q4, Q5

---

[← Operators and Precedence](04-c-operators.md) · [Index](../README.md) · [Functions, Recursion, Storage Classes →](06-c-functions-recursion-storage.md)
