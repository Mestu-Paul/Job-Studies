# 10. Memory Layout, Dynamic Memory and File Handling

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## How a C program's memory is laid out

### What happens

When a C program runs, its memory is divided into areas, each for a different kind of data. From low addresses to high:

1. **Text (code) segment.** The machine instructions of the program. It is usually **read-only**, so a bug can't overwrite the code. String literals like `"Hello"` are kept in a read-only area too, which is why changing one through a `char *` crashes.
2. **Initialized data segment.** Global and `static` variables that were given a starting value: `int rate = 5;` outside any function.
3. **BSS segment.** Global and `static` variables **without** a starting value. The system fills this area with zeros before `main` starts, which is exactly why globals and statics default to 0.
4. **Heap.** Memory that the program asks for **while running**, with `malloc` and friends. It grows upward, toward higher addresses.
5. **Stack.** Local variables, function parameters and return addresses, one **stack frame** per function call (note 06). It grows downward. When a function returns, its frame is removed automatically.

The stack is fast and automatic, but small (often a few megabytes) and short-lived: a local variable dies when its function returns. Very deep recursion, or a huge local array like `int big[10000000];`, can use up the stack and cause a **stack overflow**. The heap is large and long-lived: memory there stays until the program frees it, so it can outlive the function that allocated it. But the programmer must manage it by hand.

### Key points

| Segment | Holds | Notes |
|---|---|---|
| Text | program code | read-only |
| Data | initialised globals and statics | |
| BSS | uninitialised globals and statics | zero-filled, hence the default 0 |
| Heap | `malloc`/`calloc`/`realloc` memory | grows up; freed by the programmer |
| Stack | locals, parameters, return addresses | grows down; freed automatically on return |

- Locals are on the **stack**; `malloc` memory is on the **heap**; globals and statics are in **data/BSS**.
- Stack overflow: recursion too deep, or very large local arrays.

## Dynamic memory: malloc, calloc, realloc, free

### What happens

Suppose a program reads how many customers there are, `n`, and must store a balance for each. With a plain array you'd have to guess the size in advance. **Dynamic memory allocation** asks for exactly the needed amount at run time, from the heap. The functions are declared in **`<stdlib.h>`**.

```c
int n = 5;
int *a = malloc(n * sizeof(int));    // room for 5 ints = 20 bytes
if (a == NULL) {                     // allocation failed
    printf("Out of memory");
    return 1;
}
for (int i = 0; i < n; i++) a[i] = i * i;   // use it like an array
```

`malloc(size)` reserves `size` **bytes** and returns the address of the first byte as a `void *` (in C it converts to `int *` automatically; C++ needs a cast). If there isn't enough memory, it returns **`NULL`**, so the result should always be checked. Using `sizeof(int)` instead of writing 4 keeps the code correct on any machine. The memory from `malloc` is **not initialised**: it holds garbage until you write to it.

`calloc(count, size)` reserves `count × size` bytes and **fills them with zeros**. `calloc(4, sizeof(int))` gives four ints, all 0. Note the two arguments, against `malloc`'s one.

`realloc(ptr, new_size)` changes the size of a block you already have. If it can, it grows the block where it is; if not, it reserves a new block, **copies the old contents**, frees the old block, and returns the new address. That's why you must use the returned pointer: `a = realloc(a, 10 * sizeof(int));`. The old values are kept; the new part is not initialised. (`realloc(NULL, size)` acts like `malloc`, and `realloc(ptr, 0)` may free the block.)

`free(ptr)` gives the memory back. Heap memory is **never freed automatically** while the program runs; C has no garbage collector. Three mistakes follow from that:

- **Memory leak:** forgetting to `free`, or losing the only pointer to a block (for example, assigning a new address to `a` before freeing the old block). The memory stays reserved but can never be used again. A long-running program that leaks keeps growing.
- **Dangling pointer:** using the memory **after** `free`. The pointer still holds the old address, but the block no longer belongs to you (note 08). Setting `a = NULL;` right after `free(a);` prevents accidental use.
- **Double free:** calling `free` twice on the same block is undefined behaviour and can crash the program. (`free(NULL)` is safe and does nothing.)

C++ uses the operators `new` and `delete` instead: `int *p = new int[5];` and `delete[] p;`.

### Key points

| Function | Arguments | Initial content | Returns |
|---|---|---|---|
| `malloc` | total bytes | **garbage** | `void *` or NULL |
| `calloc` | count, size of each | **zero** | `void *` or NULL |
| `realloc` | old pointer, new size | old data kept, new part garbage | new address (may move) or NULL |
| `free` | pointer | | nothing (`void`) |

- Header: **`<stdlib.h>`**. Memory comes from the **heap**.
- Always check for `NULL`. Always `free` what you allocate.
- **Memory leak** = allocated but never freed. **Dangling pointer** = used after `free`. **Double free** = undefined behaviour.
- Use the pointer that `realloc` returns; the block may have moved.
- C has no garbage collector. C++: `new`/`delete`, `new[]`/`delete[]`.

## File handling

### What happens

Data in variables disappears when the program ends. To keep it, the program writes it to a **file**. C works with files through a pointer to a `FILE` structure, using functions from `<stdio.h>`. Every file job follows three steps: open, read or write, close.

```c
FILE *fp = fopen("accounts.txt", "w");    // 1. open for writing
if (fp == NULL) {                          // could not open
    printf("Cannot open file");
    return 1;
}
fprintf(fp, "Bank %d\n", 2026);            // 2. write
fputc('X', fp);
fclose(fp);                                // 3. close
```

`fopen` takes the file name and a **mode**, and returns a `FILE *`, or `NULL` if the file can't be opened (for example, opening for reading a file that doesn't exist). `fclose` writes out anything still waiting in the buffer and releases the file; forgetting it can lose the last data written.

The modes:
- `"r"`: read. The file **must exist**, or `fopen` returns NULL.
- `"w"`: write. Creates the file, or, if it exists, **erases its contents** first.
- `"a"`: append. Creates the file if needed; every write goes to the **end**, keeping the old contents.
- `"r+"`: read and write an existing file. `"w+"`: read and write, erasing first. `"a+"`: read and append.
- Add `b` for a binary file: `"rb"`, `"wb"`, `"ab"`.

Reading a file one character at a time until the end:

```c
FILE *fp = fopen("accounts.txt", "r");
int ch, count = 0;
while ((ch = fgetc(fp)) != EOF)
    count++;
fclose(fp);
```

`fgetc` returns the next character, or **`EOF`** (a constant, usually −1) when there's nothing left. That's why `ch` is an `int`, not a `char`: it must be able to hold every character value **and** the extra value EOF. The file written above holds `Bank 2026\n` and `X`, 11 characters, so `count` is 11.

To move around inside a file: `fseek(fp, offset, origin)` moves the position (origin is `SEEK_SET` for the start, `SEEK_CUR` for the current position, `SEEK_END` for the end), `ftell(fp)` reports the current position in bytes, and `rewind(fp)` goes back to the start. `fseek(fp, 0, SEEK_END)` followed by `ftell(fp)` gives the file size.

Three file pointers are open automatically when any program starts: **`stdin`** (the keyboard), **`stdout`** (the screen) and **`stderr`** (the screen, for error messages). `printf(...)` is the same as `fprintf(stdout, ...)`.

### Key points

| Function | Does |
|---|---|
| `fopen(name, mode)` | opens; returns `FILE *` or **NULL** |
| `fclose(fp)` | flushes and closes |
| `fgetc(fp)` / `fputc(c, fp)` | read / write one character (`getc`/`putc` are the same) |
| `fgets(s, n, fp)` / `fputs(s, fp)` | read a line / write a string |
| `fscanf` / `fprintf` | formatted read / write |
| `fread` / `fwrite` | read / write binary blocks |
| `fseek` / `ftell` / `rewind` | move / report / reset the position |
| `feof(fp)` | true after a read hit the end |

- Modes: `"r"` (must exist), `"w"` (creates or **erases**), `"a"` (adds at the end), `+` for both read and write, `b` for binary.
- `fgetc` returns **EOF** (−1) at the end; store its result in an `int`.
- Standard streams: `stdin`, `stdout`, `stderr`.
- Text files store characters; binary files store raw bytes (as in memory).

## Revision sheet

| Item | Fact |
|---|---|
| Locals | stack |
| `malloc` memory | heap |
| Uninitialised globals | BSS, zero |
| `malloc(n)` | n bytes, garbage |
| `calloc(n, s)` | n × s bytes, zeroed |
| `realloc` | resize, may move, keeps data |
| Failure | returns NULL |
| Header | `<stdlib.h>` |
| Never freed | memory leak |
| Used after free | dangling pointer |
| `"w"` on an existing file | erases it |
| `"a"` | writes at the end |
| `"r"` on a missing file | NULL |
| End of file | `EOF` (−1) |
| Standard streams | stdin, stdout, stderr |

## Self-check (without looking)

- [ ] Name the five memory segments and what each holds.
- [ ] What is the difference between `malloc(10 * sizeof(int))` and `calloc(10, sizeof(int))`?
- [ ] Why must you use the value returned by `realloc`?
- [ ] What is a memory leak? How is it different from a dangling pointer?
- [ ] What happens when you open an existing file with `"w"`? With `"a"`?
- [ ] Why is the result of `fgetc` stored in an `int`?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) questions 25–35
- [ ] Written: [written-01](../written-01.md) Q13, Q14

---

[← struct, union, enum](09-c-struct-union-enum.md) · [Index](../README.md) · [Preprocessor and Macros →](11-c-preprocessor-macros.md)
