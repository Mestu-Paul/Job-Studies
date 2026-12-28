# 08. Pointers

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## What a pointer is

### What happens

Every variable lives somewhere in memory, and every byte of memory has a number, its **address**. When you write `int x = 10;`, the 4 bytes of `x` might sit at addresses 1000 to 1003, and we say "the address of `x` is 1000".

A **pointer** is a variable that holds an address. Two operators work with pointers:
- **`&` (address-of)**: `&x` gives the address of `x`, here 1000.
- **`*` (dereference, or indirection)**: `*p` means "the variable at the address stored in `p`".

```c
int x = 10;
int *p = &x;    // p holds the address of x
*p = 20;        // write 20 into the variable p points to, which is x
printf("%d %d", x, *p);    // 20 20
```

The declaration `int *p` says: `p` is a pointer, and the thing it points to is an `int`. After `p = &x`, `p` holds 1000. `*p` follows that address and reaches `x` itself. So `*p = 20` changes `x`, and reading `*p` gives the same value as reading `x`. The pointer is a second way to reach the same variable.

Notice that `*` means two different things depending on where it appears. In a **declaration** (`int *p`), it marks `p` as a pointer. In an **expression** (`*p = 20`), it dereferences. And in `int *p, q;` only `p` is a pointer; `q` is a plain `int`, because the `*` belongs to the name, not to the type.

A pointer has its own size, the size of an address, whatever it points to: **8 bytes on a 64-bit system** (4 on 32-bit). So `sizeof(int *)`, `sizeof(char *)` and `sizeof(double *)` are all 8, while `sizeof(*p)` for an `int *p` is 4, the size of the int it points to.

The type of a pointer matters because it tells C how many bytes to read at the address and how to interpret them. That's why you can't freely assign an `int *` to a `double *`.

### Key points

- Pointer = variable holding an **address**. `&x` = address of x. `*p` = value at the address in p.
- `int *p = &x;` then `*p = 20;` changes `x`.
- `int *p, q;` declares one pointer and one int.
- `sizeof` any pointer = 8 on 64-bit (4 on 32-bit). `sizeof(*p)` = size of the pointed-to type.
- Print an address with `%p`.
- `*&x` is `x`; `&*p` is `p`.

## Special pointers: NULL, void, wild and dangling

### What happens

A pointer that points nowhere should hold **`NULL`**, a special value (address 0) that means "no object". Dereferencing a NULL pointer is undefined behaviour and usually crashes the program with a segmentation fault, so code checks first: `if (p != NULL) ...`. Functions like `malloc` and `fopen` return NULL to report failure.

A **`void *`** is a **generic pointer**: it can hold the address of any type. `malloc` returns a `void *` for that reason. But C doesn't know what type is at that address, so you **can't dereference a `void *`** directly, and you can't do arithmetic on it in standard C. You first convert it to a real pointer type: `int *ip = (int *) vp;`.

A **wild pointer** is a pointer that was never initialised: `int *p;` as a local holds a garbage address. Writing `*p = 5;` writes to a random place in memory.

A **dangling pointer** points to memory that **was** valid but no longer is. Two common ways to get one:

```c
int *p = malloc(sizeof(int));
free(p);         // memory given back
*p = 5;          // p still holds the old address: dangling, undefined behaviour
```

```c
int *bad(void) {
    int x = 5;
    return &x;   // x is a local; its stack frame is gone after return
}
```

In the second case `x` disappears when `bad` returns, so the caller receives the address of a dead variable. The fix for the first case is to set `p = NULL;` right after `free(p)`.

### Key points

- **NULL pointer**: points to nothing; dereferencing it crashes (segmentation fault).
- **`void *`** (generic pointer): holds any address; must be cast before dereferencing; no arithmetic in standard C.
- **Wild pointer**: uninitialised pointer.
- **Dangling pointer**: points to freed memory or to a local variable that has gone out of scope.
- Fix: initialise pointers (to NULL if nothing else), set to NULL after `free`, never return the address of a local.

## Pointer arithmetic

### What happens

Adding an integer to a pointer moves it by that many **elements**, not bytes. Suppose `int a[] = {10, 20, 30, 40};` starts at address 1000, and `int *q = a;`. Each int is 4 bytes, so `a[1]` is at 1004, `a[2]` at 1008, and so on.

`q + 1` is **1004**, not 1001: C multiplies the 1 by `sizeof(int)`. So `*(q + 2)` is the value at 1008, which is 30. For a `char *`, `+ 1` moves 1 byte; for a `double *`, 8 bytes. In general, `p + n` adds `n × sizeof(*p)` to the address.

The allowed operations:
- pointer + integer, pointer − integer, `p++`, `p--`: move by elements.
- pointer − pointer (both into the same array): gives the number of **elements** between them. With `r = &a[3]` and `s = &a[0]`, `r - s` is **3**, not 12.
- comparing pointers into the same array with `<`, `>`, `==`.

Not allowed: adding two pointers (`p + q`), multiplying or dividing pointers. These are compile errors, because they have no meaning.

This is exactly how arrays work. `a[i]` is defined as `*(a + i)`: start at the address of `a[0]`, move `i` elements, take the value. That's why an array name can be used like a pointer. One difference: an array name is not a variable, so `a++` or `a = q` is a compile error, while `q++` is fine.

### Key points

- `p + n` moves by **n × sizeof(*p)** bytes. For `int *p` at 1000, `p + 1` = 1004.
- Pointer − pointer = number of **elements** between them.
- Not allowed: pointer + pointer, pointer × number, pointer / number.
- `a[i]` ≡ `*(a + i)`. The array name gives the address of `a[0]`.
- `a++` on an array name is an error; `p++` on a pointer is fine.

## `*p++`, `(*p)++`, `++*p` and `*++p`

### What happens

These four look alike but do different things, and they are the most-asked pointer question. Two rules decide everything: postfix `++` binds tighter than `*`, and prefix `++` and `*` (both unary) group **right to left**.

Use `int a[] = {10, 20, 30, 40};` and `int *q = a;` (so `*q` is 10), and start fresh for each line.

1. **`v = *q++;`** Postfix `++` binds first, so this is `*(q++)`. `q++` gives the **old** address (of `a[0]`) and then moves `q` to `a[1]`. The `*` reads the old address. Result: `v` = 10, `q` now points to 20, and the **array is unchanged**. This idiom means "read the current element, then move to the next one".
2. **`v = (*q)++;`** The brackets force `*` first: take the value 10, then post-increment **that value**. Result: `v` = 10 (old value), and `a[0]` becomes **11**. The pointer doesn't move.
3. **`v = ++*q;`** Right to left: `*q` first (the value 10), then pre-increment it. Result: `a[0]` becomes 11, and `v` = **11**. The pointer doesn't move.
4. **`v = *++q;`** Right to left: `++q` first moves the pointer to `a[1]`, then `*` reads it. Result: `v` = **20**, array unchanged.

So the brackets and the order decide whether the **pointer** moves or the **value** changes.

Your 11 Dec 2026 exam asked: "Which expression does NOT increment the pointed value by 1?" with options like `P++`, `P += 1`, `*P = *P + 1` and `*P++`. `P++` and `P += 1` move the pointer, `*P++` reads the value and moves the pointer, and only `*P = *P + 1` (or `(*P)++`, `++*P`, `*P += 1`) actually adds 1 to the value. The question bank discusses which answer the real options gave.

### Key points

| Expression | Same as | Pointer moves? | Value changes? | With `*q` = 10 |
|---|---|---|---|---|
| `*q++` | `*(q++)` | yes, after reading | no | gives 10, q to next |
| `(*q)++` | | no | yes, after reading | gives 10, value 11 |
| `++*q` | `++(*q)` | no | yes, before reading | gives 11, value 11 |
| `*++q` | `*(++q)` | yes, before reading | no | gives 20 |

- Value-incrementing forms: `(*p)++`, `++*p`, `*p += 1`, `*p = *p + 1`.
- Pointer-moving forms: `p++`, `++p`, `p += 1`, `*p++`, `*++p`.
- `*p + 1` adds 1 to the value (just reads it, doesn't store); `*(p + 1)` reads the next element.

## Pointers to pointers, const pointers and function pointers

### What happens

A pointer is a variable too, so it has an address, and another pointer can hold that address. That is a **pointer to a pointer**:

```c
int y = 5;
int *py = &y;      // py points to y
int **ppy = &py;   // ppy points to py
**ppy = 7;         // follow two addresses: ppy to py, py to y
printf("%d", y);   // 7
```

`*ppy` is `py`, and `**ppy` is `y`. Pointers to pointers are used for arrays of strings (`char **argv`) and for functions that must change a caller's pointer.

**`const` with pointers** depends on which side of the `*` it is on. Read the declaration **from right to left**:
- `const int *p` (or `int const *p`): "p is a pointer to a const int". You **can't change the value** through `p` (`*p = 1` is an error), but you can make `p` point elsewhere (`p = &y` is fine).
- `int *const p = &x`: "p is a const pointer to an int". You **can change the value** (`*p = 30` is fine), but `p` must always point to `x` (`p = &y` is an error). It must be initialised when declared.
- `const int *const p`: neither can change.

A **function pointer** holds the address of a function, so a function can be chosen at run time or passed to another function (as `qsort` takes a comparison function):

```c
int add(int a, int b) { return a + b; }

int (*fp)(int, int) = add;   // fp points to a function taking (int, int) and returning int
printf("%d", fp(2, 3));      // 5
```

The brackets in `(*fp)` are required. Without them, `int *fp(int, int);` declares a **function** that returns an `int *`, which is something else entirely.

Pointers also work with 2-D arrays: `m[i][j]` is `*(*(m + i) + j)`. For `int m[2][3] = {{1, 2, 3}, {4, 5, 6}}`, `*(*(m + 1) + 1)` is row 1, column 1: **5**.

### Key points

- `int **pp = &p;` then `**pp` is the original variable.
- `const int *p`: value is read-only through p; p can move.
- `int *const p`: p can't move; the value can change.
- `const int *const p`: neither.
- Function pointer: `int (*fp)(int, int) = add;` called as `fp(2, 3)` or `(*fp)(2, 3)`.
- `int *f(int);` is a function returning a pointer; `int (*f)(int);` is a pointer to a function.
- `int *arr[5]`: an array of 5 pointers. `int (*arr)[5]`: one pointer to an array of 5 ints.
- `m[i][j]` ≡ `*(*(m + i) + j)`.

## Revision sheet

| Item | Fact |
|---|---|
| `&x` / `*p` | address of x / value at p |
| `sizeof(any pointer)` on 64-bit | 8 |
| `int *p, q;` | p pointer, q int |
| NULL pointer | points nowhere; dereference crashes |
| `void *` | generic; cast before use |
| Dangling | after `free`, or address of a dead local |
| Wild | uninitialised pointer |
| `int *p` at 1000: `p + 1` | 1004 |
| `&a[3] - &a[0]` | 3 |
| pointer + pointer | not allowed |
| `*p++` | read, then move the pointer |
| `(*p)++` | read, then add 1 to the value |
| `++*p` | add 1 to the value, then read |
| `*++p` | move, then read |
| `const int *p` | can't change `*p` |
| `int *const p` | can't change `p` |
| `int (*fp)(int)` | pointer to function |
| `*(*(m + i) + j)` | `m[i][j]` |

## Self-check (without looking)

- [ ] `int x = 4, *p = &x; *p = *p * 3;` What is x?
- [ ] A `double *d` holds 2000. What is `d + 3`?
- [ ] With `int a[] = {5, 6, 7}; int *p = a;`, what does each of `*p++`, `(*p)++`, `++*p`, `*++p` give (starting fresh each time)?
- [ ] What is the difference between a dangling pointer and a wild pointer?
- [ ] Why can't you dereference a `void *`?
- [ ] Which of these can change: `const int *p` and `int *const p`?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) questions 1–14
- [ ] Written: [written-01](../written-01.md) Q11

---

[← Arrays and Strings](07-c-arrays-strings.md) · [Index](../README.md) · [struct, union, enum →](09-c-struct-union-enum.md)
