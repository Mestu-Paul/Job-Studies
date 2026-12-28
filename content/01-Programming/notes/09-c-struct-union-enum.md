# 09. struct, union, enum and typedef

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## Structures

### What happens

An array groups many values of the **same** type. A bank account, though, has an account number (an int), a balance (a float) and a holder's name (a string): different types that belong together. A **structure** (`struct`) groups such values under one name:

```c
struct Account {
    int no;
    float balance;
    char name[30];
};
```

This **declares a new type**, `struct Account`, and creates no variable yet; note the semicolon after the closing brace, which is required. The parts inside are called **members** (or fields). Now variables of this type can be made, and their members reached with the **dot operator** `.`:

```c
struct Account a1 = {101, 500.5, "Rahim"};   // values in member order
a1.balance = a1.balance + 100;
printf("%d %s %.1f", a1.no, a1.name, a1.balance);   // 101 Rahim 600.5
```

When you have a **pointer** to a structure, you reach a member with the **arrow operator** `->`. `p->balance` is short for `(*p).balance`. The brackets in `(*p).balance` are needed, because `.` binds tighter than `*`: `*p.balance` would mean `*(p.balance)`, which is an error here.

```c
struct Account *p = &a1;
p->balance += 10;          // same as (*p).balance += 10
```

Structures can be assigned as a whole: `struct Account a2 = a1;` copies **every member** (including the `name` array) into `a2`. After that, `a1` and `a2` are independent, and changing `a2.balance` doesn't affect `a1`. Passing a struct to a function also copies the whole struct (call by value), which is why large structs are usually passed by pointer.

But you can't compare two structures with `==`: `if (a1 == a2)` is a compile error. Compare member by member.

A struct can contain another struct (**nested** structure), and you can make arrays of structs: `struct Account list[100];` and then `list[3].balance`. A struct can't contain a member of its own type, but it **can** contain a **pointer** to its own type, which is how linked lists are built: `struct Node { int data; struct Node *next; };` is a **self-referential structure**.

### Key points

- `struct` groups members of **different types**. The declaration ends with `;`.
- Member access: `var.member`; through a pointer: `ptr->member`, which equals `(*ptr).member`.
- Assignment `a2 = a1` copies all members. Comparison `a1 == a2` is a **compile error**.
- Passing a struct to a function copies it; pass a pointer to avoid the copy or to modify the original.
- Self-referential structure: contains a pointer to its own type (linked list node).
- Partial initialization sets the remaining members to 0.

## Size of a structure: padding

### What happens

You'd expect a struct's size to be the sum of its members' sizes. Often it's **larger**. Look at:

```c
struct A { char c; int i; char d; };
```

The members add up to 1 + 4 + 1 = 6 bytes, but `sizeof(struct A)` is **12**. The reason is **alignment**. Most CPUs read an `int` fastest (and some can only read it at all) when it sits at an address that's a multiple of 4. So the compiler places members carefully:

1. `c` goes at offset 0 (1 byte).
2. `i` needs a multiple of 4, so the compiler skips offsets 1, 2 and 3, leaving 3 unused **padding** bytes, and puts `i` at offset 4 to 7.
3. `d` goes at offset 8.
4. The total is now 9, but the whole struct must also be a multiple of its strictest member's alignment (4), so that every element of an array of these structs stays aligned. 3 more padding bytes are added at the end: **12**.

Reorder the same members, largest first:

```c
struct B { int i; char c; char d; };
```

`i` at 0 to 3, `c` at 4, `d` at 5, then 2 padding bytes to reach a multiple of 4: **8**. Same data, 4 bytes less. A struct of only chars, `struct { char a, b, c; }`, needs no padding: 3 bytes. A `char` followed by a `double` (8-byte alignment) is 1 + 7 padding + 8 = **16**.

Exam questions often give sizes and expect padding to be counted; some older questions ignore padding and expect the plain sum. Read the options: if the plain sum is there and no padded value is, they expect the sum.

### Key points

- `sizeof(struct)` ≥ sum of member sizes, because of **padding** for alignment.
- Each member starts at a multiple of its own size (for basic types); the total is rounded up to a multiple of the largest member's alignment.
- `struct { char c; int i; char d; }` = 12; `struct { int i; char c; char d; }` = 8; `struct { char c; double x; }` = 16.
- Ordering members from largest to smallest reduces padding.
- `#pragma pack(1)` (compiler-specific) removes padding.

## Unions

### What happens

A **union** is written like a struct, but **all its members share the same memory**. They all start at the same address and overlap, so the union can hold only **one** member's value at a time.

```c
union U { int i; char c; double d; };
```

`sizeof(union U)` is **8**, the size of its largest member (`double`), not the sum. Writing to one member overwrites the others. If you store `u.i = 65;` and then read `u.c`, you're reading the first byte of the same memory. On a normal PC (little-endian, which stores the lowest byte first) that byte is 65, so `u.c` is `'A'`.

A union's size is at least its largest member, rounded up for alignment: `union { int i; char c[6]; }` is not 6 but **8**, a multiple of the int's 4-byte alignment.

Unions save memory when a value can be one of several types but never more than one at once, for example a message that holds either a number or a text. A classic trick also uses them to look at the bytes inside a larger value, such as checking whether a machine is little-endian.

### Key points

| | struct | union |
|---|---|---|
| Memory | each member has its own space | all members **share** one space |
| Size | sum of members + padding | size of the **largest** member (+ alignment) |
| Values held at once | all members | **one** member |
| Writing one member | others unchanged | others overwritten |

- `union { int i; char c; double d; }` = 8 bytes.
- Keyword `union`; access with `.` and `->`, as in structs.

## Enumerations and typedef

### What happens

An **enumeration** (`enum`) gives names to a set of integer constants:

```c
enum Color { RED, GREEN = 5, BLUE, WHITE = 2, BLACK };
```

The rule for values: the first name is **0** unless given a value, and every later name is **one more than the name before it**, unless given its own value. So RED = 0, GREEN = 5 (given), BLUE = 6 (5 + 1), WHITE = 2 (given), BLACK = 3 (2 + 1). Two names may even have the same value. Enum constants are ints, so they can be used in a `switch` and in arithmetic, and they make code clearer than bare numbers like `if (status == 2)`.

**`typedef`** creates a new **name** for an existing type. It doesn't create a new type, only an alias:

```c
typedef unsigned long ulong;
typedef struct { int x, y; } Point;

ulong big = 100000;
Point p = {3, 4};     // no need to write "struct" every time
```

`typedef` is handled by the compiler and follows the type rules, which makes it different from `#define` (pure text replacement by the preprocessor). The difference shows with pointers: after `typedef char *string;`, the declaration `string a, b;` makes **both** `a` and `b` pointers. After `#define string char *`, the line `string a, b;` becomes `char * a, b;`, which makes only `a` a pointer and `b` a plain `char`.

**Bit fields** let struct members use a set number of bits: `struct { unsigned a : 3; unsigned b : 5; }` gives `a` 3 bits (values 0 to 7) and `b` 5 bits (0 to 31). Storing 9 in `a` keeps only the low 3 bits of 1001, so `a` becomes 1. You can't take the address of a bit field.

### Key points

- `enum`: first value 0; each next = previous + 1 unless set. `{ RED, GREEN = 5, BLUE }` gives 0, 5, 6.
- Enum constants are `int`s.
- `typedef` = new name for an existing type (no new type). Handled by the compiler.
- `typedef char *string; string a, b;` makes two pointers; with `#define`, only the first is a pointer.
- Bit field `unsigned a : 3` holds 0 to 7; no `&` on a bit field.

## Revision sheet

| Item | Fact |
|---|---|
| Member access | `s.m`; through pointer `p->m` = `(*p).m` |
| `s1 = s2` | allowed, copies all members |
| `s1 == s2` | compile error |
| Struct size | sum + padding |
| `{char; int; char}` / `{int; char; char}` | 12 / 8 |
| Union size | largest member (+ alignment) |
| Union members | share memory; one value at a time |
| Linked-list node | self-referential struct (pointer to own type) |
| `enum {A, B = 5, C}` | 0, 5, 6 |
| `typedef` | alias, compiler; `#define` = text, preprocessor |
| Bit field `:3` | values 0 to 7 |

## Self-check (without looking)

- [ ] What is the difference between `p->x` and `p.x`, and when is each used?
- [ ] Why is `sizeof(struct { char a; int b; })` usually 8, not 5?
- [ ] What is the size of `union { char c[10]; int i; }` on a 4-byte-int system?
- [ ] What are the values in `enum { A = 3, B, C = 10, D };`?
- [ ] Why is `typedef` safer than `#define` for pointer types?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) questions 15–24
- [ ] Written: [written-01](../written-01.md) Q12

---

[← Pointers](08-c-pointers.md) · [Index](../README.md) · [Dynamic Memory and Files →](10-c-dynamic-memory-files.md)
