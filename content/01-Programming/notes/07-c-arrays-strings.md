# 07. Arrays and Strings

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## One-dimensional arrays

### What happens

An **array** is a fixed number of elements of the **same type**, stored **next to each other** in memory. `int marks[5];` reserves room for 5 ints, 5 × 4 = 20 bytes in a row. The elements are reached by an **index** in square brackets, and the index **starts at 0**: the elements are `marks[0]` to `marks[4]`. There is no `marks[5]`.

An array can be given values when it's declared:
- `int a[5] = {1, 2, 3, 4, 5};` fills all five.
- `int a[5] = {1, 2};` fills the first two and sets **the rest to 0**. So `int a[100] = {0};` is the usual way to make an all-zero array.
- `int a[] = {4, 5, 6};` leaves out the size, and the compiler counts the values: the size is **3**.
- `int a[5];` as a local variable, with no values given, holds **garbage** (as a global or `static`, all zeros).
- `int a[2] = {1, 2, 3};` gives more values than room: a compile error (or a warning, depending on the compiler).

The size of an array is fixed when it is created. In C89 it must be a constant; C99 allows a size from a variable for local arrays (`int a[n];`, a **variable-length array**), but it still can't change after creation.

**C does not check array bounds.** If you write `marks[5] = 90;` or `marks[-1] = 90;`, the compiler accepts it, and at run time the program writes into whatever memory lies next to the array. That is **undefined behaviour**: it may corrupt another variable, crash, or appear to work. This is one of the main sources of bugs and security holes in C programs (a **buffer overflow**).

To find how many elements an array has, divide its total size by the size of one element: for `int b[] = {4, 5, 6};`, `sizeof(b)` is 12 bytes and `sizeof(b) / sizeof(b[0])` is 12 / 4 = **3**.

Under the hood, the array's name stands for the **address of its first element**, and `a[i]` is defined as `*(a + i)`: "go i elements past the start, and take the value there" (note 08). Because addition can be written either way round, `a[i]`, `*(a + i)`, `*(i + a)` and even `i[a]` all mean the same thing. `1[b]` is legal C and equals `b[1]`.

### Key points

- Index starts at **0**; last index is size − 1.
- `int a[5] = {1, 2};` gives `1 2 0 0 0`. `int a[5] = {0};` is all zeros.
- `int a[] = {4, 5, 6};` has size 3. Too many initializers is an error.
- Uninitialized local array: garbage. Global/static: zeros.
- **No bounds checking**: `a[5]` in a 5-element array is undefined behaviour (buffer overflow).
- Number of elements: `sizeof(a) / sizeof(a[0])`.
- `a[i]` ≡ `*(a + i)` ≡ `i[a]`.
- Arrays can't be assigned as a whole: `a = b;` is a compile error. Copy element by element (or with `memcpy`).

## Passing arrays to functions

### What happens

When you pass an array to a function, C does **not** copy the array. It passes only the **address of the first element**. Inside the function, the parameter is really a **pointer**, even if it's written with brackets:

```c
void f(int a[]) {           // same as: void f(int *a)
    printf("%zu", sizeof(a));   // 8 on a 64-bit PC: the size of a pointer
    a[0] = 99;
}

int b[] = {4, 5, 6};
f(b);
printf("%d", b[0]);         // 99
```

Two things follow from this. First, the function **changes the caller's array**, because it works through the address of the original elements; there is no copy. Second, inside the function `sizeof(a)` gives the size of a **pointer** (8 bytes on a 64-bit system, 4 on 32-bit), not the size of the array. The function has no way to know how many elements there are, so the length must be passed as a separate parameter: `void print(int a[], int n)`. This "array turns into a pointer to its first element" rule is called **array decay**.

### Key points

- An array argument is passed as a **pointer to its first element**; no copy is made.
- The function **can modify** the caller's elements.
- Inside the function, `sizeof(param)` is the pointer size (8 or 4), not the array size. Pass the length separately.
- `int a[]` and `int *a` are the same as parameters.

## Two-dimensional arrays

### What happens

`int m[2][3];` is an array of 2 rows, each row an array of 3 ints: a table with 2 rows and 3 columns, 6 ints, 24 bytes. `m[1][2]` is row 1, column 2 (both counted from 0).

```c
int m[2][3] = { {1, 2, 3},
                {4, 5, 6} };
```

Memory is a single line of bytes, so the table has to be laid out in a line. C uses **row-major order**: all of row 0 first, then all of row 1. In memory the values are `1 2 3 4 5 6`. (Fortran and MATLAB use column-major order, column by column: `1 4 2 5 3 6`.)

When initialising, you may leave out the **number of rows** but never the number of columns: `int m[][3] = {1, 2, 3, 4};` has 3 columns, so 4 values need 2 rows. It becomes `{ {1, 2, 3}, {4, 0, 0} }`, and missing values are 0. `int m[2][] = ...` is a compile error, because the compiler needs the row length to know where each row starts.

The exam often asks for the **address of an element**. In row-major order, to reach `m[i][j]` you skip i whole rows (i × columns elements) and then j more elements:

address of `m[i][j]` = base + (i × number_of_columns + j) × element_size

For `int a[3][4]` starting at address 1000, with 4-byte ints, `a[2][1]` is at 1000 + (2 × 4 + 1) × 4 = 1000 + 36 = **1036**.

In column-major order, you skip j whole columns (j × rows elements) and then i more:

address of `m[i][j]` = base + (j × number_of_rows + i) × element_size

For the same `a[2][1]` that's 1000 + (1 × 3 + 2) × 4 = **1020**.

If the array's indexes start at 1 instead of 0 (common in exam questions), subtract 1 from i and j first.

### Key points

- `int m[R][C]`: R rows, C columns, R × C elements.
- C stores 2-D arrays in **row-major** order.
- Row count can be left out in an initialization; column count can't.
- Row-major address: base + (i × C + j) × size. Column-major: base + (j × R + i) × size.
- `int a[3][4]`, base 1000, 4-byte int: `a[2][1]` is at 1036 (row-major).
- Passing to a function: the column size is required, `void f(int m[][3], int rows)`.

## Strings

### What happens

C has no separate string type. A **string** is a `char` array that ends with the **null character `'\0'`** (the value 0). Every string function finds the end of the text by looking for that `'\0'`.

```c
char s[] = "Bank";
```

The compiler makes an array of **5** chars: `'B' 'a' 'n' 'k' '\0'`. So `sizeof(s)` is 5 (the whole array, including the null), while `strlen(s)` is **4** (characters before the null). With `char t[10] = "Bank";`, `sizeof(t)` is 10 (the array is 10 bytes) but `strlen(t)` is still 4; the unused bytes are filled with `'\0'`.

`strlen` stops at the **first** `'\0'` it meets, even if more text follows: `char x[] = "abc\0def";` has `sizeof` 8 but `strlen` 3, and `printf("%s", x)` prints only `abc`.

A string literal can also be pointed to: `char *p = "Hello";`. This is different from an array. `p` is a pointer to a literal that lives in **read-only** memory, so `p[0] = 'J';` is **undefined behaviour** (it usually crashes), while `char s[] = "Hello"; s[0] = 'J';` is fine, because the array is your own copy. Pointer arithmetic works on both: `*(p + 1)` is `'e'`, and `printf("%s", p + 2)` prints `llo`.

Because a string is an array, `==` doesn't compare text. In `if (w == "Hi")`, both sides are addresses, so it compares **addresses** and is almost always false. Compare text with `strcmp`. In the same way, `s = "new text";` is an error for an array `s`; copy with `strcpy`.

The standard string functions are in `<string.h>`:
- `strlen(s)`: length, not counting `'\0'`.
- `strcpy(dest, src)`: copies `src` (with its `'\0'`) into `dest`. `dest` must be big enough: copying `"four"` needs 5 bytes. C does not check; too small a `dest` is a buffer overflow.
- `strcat(dest, src)`: appends `src` to the end of `dest`. `"Dhaka"` + `"City"` gives `"DhakaCity"`, length 9.
- `strcmp(a, b)`: compares character by character using ASCII codes. Returns **0 if equal**, a **negative** number if `a` comes first, a **positive** number if `a` comes later. Upper case comes before lower case in ASCII, so `strcmp("Apple", "apple")` is negative.
- `strncpy`, `strncat`, `strncmp`: the same with a maximum count `n`.
- `strchr(s, c)`, `strstr(s, sub)`: find a character or a substring; return a pointer to it, or `NULL`.
- `strrev`, `strupr`, `strlwr` exist only in some compilers (Turbo C, Microsoft), not in standard C.

Character functions are in `<ctype.h>`: `isalpha`, `isdigit`, `isspace`, `isupper`, `islower`, `toupper`, `tolower`. Without them, ASCII arithmetic does the same job: adding 32 to an upper-case letter gives its lower-case letter.

### Key points

- String = `char` array ending in **`'\0'`**.
- `char s[] = "Bank";`: `sizeof` 5, `strlen` 4. `char t[10] = "Bank";`: `sizeof` 10, `strlen` 4.
- `strlen` stops at the first `'\0'`.
- `char *p = "Hi";` points to a read-only literal; changing `p[0]` is undefined behaviour. `char s[] = "Hi";` is a modifiable copy.
- Compare text with `strcmp` (0 = equal), never `==`. Copy with `strcpy`, never `=`.
- `strcmp` result: 0 equal, < 0 first is smaller, > 0 first is larger (ASCII order; `'A'` < `'a'`).
- `strcat` needs room in `dest` for both strings plus `'\0'`.
- `"Bangladesh"[3]` is `'g'`: a string literal is an array too.
- Reading a line with spaces: `fgets(s, size, stdin)` (keeps the `'\n'`). `gets` was removed in C11.

## Revision sheet

| Item | Fact |
|---|---|
| First index | 0 |
| `int a[5] = {1, 2};` | 1 2 0 0 0 |
| `int a[] = {4, 5, 6};` | size 3 |
| Bounds check | none (undefined behaviour) |
| Element count | `sizeof(a) / sizeof(a[0])` |
| `a[i]` | `*(a + i)`, also `i[a]` |
| Array argument | pointer to the first element; can be modified |
| `sizeof` of an array parameter | pointer size |
| C 2-D storage | row-major |
| Row-major address of `a[i][j]` | base + (i × C + j) × size |
| `char s[] = "Bank"` | sizeof 5, strlen 4 |
| String end | `'\0'` |
| Compare strings | `strcmp` (0 = equal) |
| `char *p = "Hi"; p[0] = 'J';` | undefined behaviour |
| `strcat("Dhaka", "City")` length | 9 |

## Self-check (without looking)

- [ ] What does `int a[6] = {3, 4};` contain?
- [ ] Why does `sizeof` give a different answer inside a function that receives an array?
- [ ] `int a[4][5]`, base 2000, 2-byte ints: what is the row-major address of `a[3][2]`?
- [ ] What are `sizeof` and `strlen` of `char s[20] = "Dhaka";`?
- [ ] Why is `if (s == "yes")` wrong, and what should you write?
- [ ] What's the difference between `char s[] = "Hi";` and `char *p = "Hi";`?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) questions 25–35
- [ ] Written: [written-01](../written-01.md) Q8, Q9, Q10

---

[← Functions, Recursion, Storage Classes](06-c-functions-recursion-storage.md) · [Index](../README.md) · [Pointers →](08-c-pointers.md)
