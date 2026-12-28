# Programming — MCQ Set 03: C pointers, struct/union/enum, memory and files

> 35 questions · ~20 minutes · write your answers on the line at the bottom, then open the key. Assume a 64-bit little-endian PC: `int` is 4 bytes, pointers are 8 bytes.

**1.** What is printed?

```c
int x = 10, *p = &x;
*p = 20;
printf("%d", x);
```

- a) 20
- b) 10
- c) An address
- d) Error

**2.** In `int *p, q;`, what is `q`?
- a) A pointer
- b) An array
- c) Undeclared
- d) An int

**3.** `int *p` holds address 1000. What is `p + 1`?
- a) 1004
- b) 1001
- c) 1008
- d) 1002

**4.** Given `int a[] = {10, 20, 30, 40}; int *q = a;`, after `v = *q++;`, what are `v` and `*q`?
- a) 10 20
- b) 20 20
- c) 11 10
- d) 10 10

**5.** Given `int a[] = {10, 20, 30, 40}; int *q = a;`, after `v = (*q)++;`, what are `v` and `a[0]`?
- a) 10 11
- b) 11 11
- c) 10 10
- d) 20 10

**6.** Given `int a[] = {10, 20, 30, 40}; int *q = a;`, after `v = ++*q;`, what are `v` and `a[0]`?
- a) 10 11
- b) 20 10
- c) 11 10
- d) 11 11

**7.** Given `int a[] = {10, 20, 30, 40}; int *q = a;`, after `v = *++q;`, what is `v`?
- a) 10
- b) 11
- c) 20
- d) 21

**8.** For `int a[] = {10, 20, 30, 40};`, what is `&a[3] - &a[0]`?
- a) 12
- b) 4
- c) Error
- d) 3

**9.** Which operation on two pointers `p` and `q` is NOT allowed?
- a) `p + 1`
- b) `p - q`
- c) `p + q`
- d) `p++`

**10.** A dangling pointer is one that:
- a) Was never initialised
- b) Points to NULL
- c) Points to any type
- d) Points to freed memory

**11.** What can NOT be done with a `void *` directly?
- a) Hold any address
- b) Be dereferenced
- c) Be compared with NULL
- d) Be returned by `malloc`

**12.** Given `const int *p = &x;`, which is an error?
- a) `*p = 5;`
- b) `p = &y;`
- c) Both
- d) Neither

**13.** Given `int *const p = &x;`, which is an error?
- a) `*p = 5;`
- b) `p = &y;`
- c) Both
- d) Neither

**14.** `int (*fp)(int);` declares:
- a) A function returning `int *`
- b) A pointer to a function
- c) An array of pointers
- d) A pointer to an array

**15.** For a structure pointer `p`, `p->bal` is the same as:
- a) `(*p).bal`
- b) `*p.bal`
- c) `&p.bal`
- d) `*(p.bal)`

**16.** `sizeof(struct { char c; int i; char d; })` is usually:
- a) 6
- b) 8
- c) 12
- d) 16

**17.** `sizeof(struct { int i; char c; char d; })` is usually:
- a) 6
- b) 8
- c) 12
- d) 10

**18.** `sizeof(union { int i; char c; double d; })` is:
- a) 13
- b) 16
- c) 4
- d) 8

**19.** What is printed?

```c
union { int i; char c; } u;
u.i = 65;
printf("%c", u.c);
```

- a) A
- b) 65
- c) Garbage
- d) Error

**20.** In `enum { RED, GREEN = 5, BLUE, WHITE = 2, BLACK };`, what are `BLUE` and `BLACK`?
- a) 2 4
- b) 6 4
- c) 3 6
- d) 6 3

**21.** `if (s1 == s2)` where `s1` and `s2` are structure variables:
- a) Compares all members
- b) Compares addresses
- c) Is a compile error
- d) Compares the first member

**22.** What is printed?

```c
struct Acc { int no; float bal; };
struct Acc a1 = {101, 500.5};
struct Acc a2 = a1;
a2.bal = 0;
printf("%.1f", a1.bal);
```

- a) 0.0
- b) 500.5
- c) Garbage
- d) Error

**23.** How many pointers does this declare?

```c
typedef char *string;
string a, b;
```

- a) 0
- b) 1
- c) 2
- d) Error

**24.** What is printed?

```c
struct { unsigned a : 3; } b;
b.a = 9;
printf("%u", b.a);
```

- a) 9
- b) 1
- c) 7
- d) 0

**25.** Local (auto) variables are stored in the:
- a) Stack
- b) Heap
- c) BSS segment
- d) Text segment

**26.** Uninitialised global variables are stored in the:
- a) Stack
- b) Heap
- c) BSS segment
- d) Text segment

**27.** Which function fills the allocated memory with zeros?
- a) `malloc`
- b) `realloc`
- c) `free`
- d) `calloc`

**28.** On failure, `malloc` returns:
- a) 0 bytes
- b) −1
- c) NULL
- d) EOF

**29.** Memory that is allocated but never freed is a:
- a) Dangling pointer
- b) Stack overflow
- c) Wild pointer
- d) Memory leak

**30.** `malloc` and `free` are declared in:
- a) `<stdio.h>`
- b) `<stdlib.h>`
- c) `<string.h>`
- d) `<memory.c>`

**31.** Opening an existing file with mode `"w"`:
- a) Appends to it
- b) Erases its contents
- c) Fails
- d) Opens it read-only

**32.** `fopen("missing.txt", "r")` on a file that doesn't exist returns:
- a) NULL
- b) EOF
- c) 0 bytes
- d) A new file

**33.** At the end of a file, `fgetc` returns:
- a) `'\0'`
- b) NULL
- c) EOF
- d) `'\n'`

**34.** Which function moves the position inside a file?
- a) `ftell`
- b) `fseek`
- c) `feof`
- d) `fclose`

**35.** Which mode writes new data after the existing contents?
- a) `"r+"`
- b) `"w+"`
- c) `"a"`
- d) `"rw"`

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | a | `*p` is `x` itself, so `*p = 20` changes `x` |
| 2 | d | The `*` belongs to `p` only; `q` is a plain `int` |
| 3 | a | Pointer arithmetic moves by `sizeof(int)` = 4 bytes |
| 4 | a | `*(q++)`: reads 10, then the pointer moves to 20; the array is unchanged |
| 5 | a | Brackets dereference first; post-increment returns the old value 10 and makes `a[0]` 11 |
| 6 | d | Right to left: `*q` then pre-increment; `a[0]` becomes 11, and `v` gets 11 |
| 7 | c | `++q` moves to `a[1]` first, then `*` reads 20 |
| 8 | d | Pointer subtraction gives the number of elements, not bytes |
| 9 | c | Adding two addresses has no meaning; `p - q` (same array) gives a count |
| 10 | d | Dangling = points to memory that was freed or went out of scope. Never initialised = wild |
| 11 | b | C doesn't know the type at a `void *`, so it must be cast before dereferencing |
| 12 | a | Pointer to const int: the value is read-only through `p`; `p` itself can move |
| 13 | b | Const pointer: `p` can't be changed; the value it points to can |
| 14 | b | `(*fp)` makes `fp` a pointer; `(int)` after it makes it a pointer to a function. `int *fp(int)` would be a function returning `int *` |
| 15 | a | `->` is short for dereference then dot. `*p.bal` means `*(p.bal)` because `.` binds tighter |
| 16 | c | 1 + 3 padding + 4 + 1 + 3 padding = 12 |
| 17 | b | 4 + 1 + 1 + 2 padding = 8; ordering by size saves space |
| 18 | d | A union is as big as its largest member, the 8-byte double |
| 19 | a | `c` shares the first byte of `i`; on a little-endian PC that byte is 65, printed as `A` |
| 20 | d | BLUE = GREEN + 1 = 6; BLACK = WHITE + 1 = 3 |
| 21 | c | Structures can be assigned but not compared with `==` |
| 22 | b | Assignment copies every member; `a2` is an independent copy |
| 23 | c | `typedef` is a real type alias, so both are `char *`. With `#define string char *`, only `a` would be a pointer |
| 24 | b | 3 bits hold 0–7; 9 is 1001, the low 3 bits are 001 |
| 25 | a | Each call gets a stack frame holding its locals |
| 26 | c | BSS holds uninitialised globals and statics, zero-filled at start-up |
| 27 | d | `calloc(n, size)` zero-fills; `malloc` leaves garbage |
| 28 | c | Allocation failure is reported with NULL; always check for it |
| 29 | d | A leak wastes memory that can never be reused. Dangling = using memory after freeing it |
| 30 | b | Dynamic memory functions are in `<stdlib.h>` |
| 31 | b | `"w"` creates the file or truncates an existing one to zero length |
| 32 | a | `"r"` requires the file to exist; failure is reported with NULL |
| 33 | c | EOF (usually −1); that is why the result is stored in an `int` |
| 34 | b | `fseek` moves; `ftell` only reports the position; `feof` tests for the end |
| 35 | c | Append mode writes at the end; `"rw"` is not a valid mode |

</details>
