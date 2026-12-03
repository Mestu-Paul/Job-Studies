# Programming & OOP — MCQ Set 01: C basics, storage classes, memory & output tracing

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which of the following is a valid identifier in C?
- a) 2total
- b) _total2
- c) total-2
- d) int

**2.** In C, which arithmetic operator cannot be used with `float` or `double` operands?
- a) +
- b) *
- c) /
- d) %

**3.** Every simple statement in C is terminated by:
- a) a period (.)
- b) a colon (:)
- c) a semicolon (;)
- d) a comma (,)

**4.** Which `printf` format specifier prints an integer in hexadecimal?
- a) %x
- b) %o
- c) %h
- d) %d

**5.** Which storage class makes a local variable keep its value between successive calls of a function?
- a) auto
- b) static
- c) register
- d) extern

**6.** Which C keyword immediately terminates the innermost loop or `switch`?
- a) continue
- b) skip
- c) break
- d) exit

**7.** In C, memory obtained with `malloc()` is released with:
- a) free()
- b) delete
- c) dealloc()
- d) release()

**8.** Which function allocates memory for an array of `n` elements and initialises every byte to zero?
- a) malloc()
- b) realloc()
- c) alloca()
- d) calloc()

**9.** A file contains the line `extern int total;`. This means:
- a) total is kept in a CPU register
- b) total is declared here but defined (given storage) elsewhere, possibly in another file
- c) total is local to the block and destroyed when the block ends
- d) total is a constant and cannot be modified

**10.** According to the C standard, `sizeof(char)` is:
- a) 2
- b) 4
- c) 1
- d) dependent on the compiler

**11.** Which standard C library function writes a single character to a file stream?
- a) fputc()
- b) fgetc()
- c) fgets()
- d) fscanf()

**12.** In C, which operator cannot be applied to a variable declared with the `register` storage class?
- a) +
- b) & (address-of)
- c) =
- d) ++

**13.** What is the value of `x`?
```c
int x = 2 + 3 * 4 - 6 / 2;
```
- a) 17
- b) 14
- c) 11
- d) 7

**14.** What is the output?
```c
int a = 7 / 2;
float b = 7 / 2;
printf("%d %.1f", a, b);
```
- a) 3 3.5
- b) 3 3.0
- c) 3.5 3.5
- d) 4 4.0

**15.** In C (C99 and later), what is the value of `-7 % 3`?
- a) -1
- b) 2
- c) 1
- d) -2

**16.** What is the output?
```c
int x = 0;
if (x = 5)
    printf("Yes %d", x);
else
    printf("No %d", x);
```
- a) No 0
- b) Yes 0
- c) No 5
- d) Yes 5

**17.** What is the output?
```c
int i, sum = 0;
for (i = 1; i <= 10; i++) {
    if (i % 3 == 0)
        continue;
    if (i == 8)
        break;
    sum += i;
}
printf("%d", sum);
```
- a) 27
- b) 19
- c) 22
- d) 12

**18.** What is the output?
```c
int a = 5, b;
b = a++ * 2;
printf("%d %d", a, b);
```
- a) 5 10
- b) 6 12
- c) 6 10
- d) 5 12

**19.** What is the output?
```c
void counter(void) {
    static int count = 0;
    count++;
    printf("%d ", count);
}

int main(void) {
    counter();
    counter();
    counter();
    return 0;
}
```
- a) 1 2 3
- b) 1 1 1
- c) 0 1 2
- d) 0 0 0

**20.** What is the output?
```c
void addTen(int *p) {
    *p = *p + 10;
}

int main(void) {
    int value = 5;
    addTen(&value);
    printf("%d", value);
    return 0;
}
```
- a) 5
- b) 10
- c) an address
- d) 15

**21.** What is the output?
```c
void swap(int x, int y) {
    int temp = x;
    x = y;
    y = temp;
}

int main(void) {
    int a = 3, b = 7;
    swap(a, b);
    printf("%d %d", a, b);
    return 0;
}
```
- a) 7 3
- b) 3 7
- c) 3 3
- d) 7 7

**22.** What is the output?
```c
int n = 2;
switch (n) {
    case 1: printf("A");
    case 2: printf("B");
    case 3: printf("C"); break;
    default: printf("D");
}
```
- a) B
- b) BCD
- c) BC
- d) ABC

**23.** What is the output?
```c
int arr[] = {10, 20, 30, 40, 50};
int *p = arr;
p += 2;
printf("%d %d", *p, *(p + 1));
```
- a) 20 30
- b) 30 40
- c) 12 13
- d) 30 31

**24.** What is the output?
```c
int nums[10];
printf("%zu", sizeof(nums) / sizeof(nums[0]));
```
- a) 40
- b) 4
- c) 20
- d) 10

**25.** What is the output?
```c
char ch = 'A';
ch = ch + 2;
printf("%c %d", ch, ch);
```
- a) C 67
- b) B 66
- c) A 65
- d) C 66

**26.** What is the output of `show(3);`?
```c
void show(int n) {
    if (n == 0)
        return;
    printf("%d ", n);
    show(n - 1);
    printf("%d ", n);
}
```
- a) 3 2 1
- b) 1 2 3 3 2 1
- c) 3 2 1 0 0 1 2 3
- d) 3 2 1 1 2 3

**27.** What is the output?
```c
char s[20] = "Bank";
strcat(s, "BD");
printf("%d", (int) strlen(s));
```
- a) 7
- b) 20
- c) 4
- d) 6

**28.** After `int a[5] = {1, 2, 3};` inside `main()`, what is the value of `a[4]`?
- a) Garbage
- b) 3
- c) 0
- d) Compilation error

**29.** What is the output?
```c
int i = 10, count = 0;
while (i > 0) {
    i -= 3;
    count++;
}
printf("%d %d", count, i);
```
- a) 4 -2
- b) 3 1
- c) 4 1
- d) 3 -2

**30.** What is the output?
```c
int x = 10;
do {
    printf("%d ", x);
    x++;
} while (x < 5);
```
- a) 10
- b) Nothing is printed
- c) 10 11 12 13 14
- d) Infinite loop

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | Identifiers may start with `_`; cannot start with a digit, contain `-`, or be a keyword |
| 2 | d | `%` needs integer operands; use `fmod()` for floating point |
| 3 | c | C statements end with `;` |
| 4 | a | `%x` = hexadecimal (`%o` octal, `%d` decimal; `%h` is only a length modifier) |
| 5 | b | A `static` local is initialised once and lives for the whole program |
| 6 | c | `break` exits the innermost loop/switch; `continue` only skips to the next iteration |
| 7 | a | `free()` releases heap memory in C; `delete` is C++ |
| 8 | d | `calloc(n, size)` allocates n × size bytes and zero-fills them; `malloc` leaves garbage |
| 9 | b | `extern` declares without defining; storage is allocated where the variable is defined |
| 10 | c | `sizeof(char)` is 1 by definition in the C standard |
| 11 | a | `fputc` writes one char; `fgetc`, `fgets`, `fscanf` all read |
| 12 | b | In C a `register` variable has no address, so `&` is a compile error |
| 13 | c | `*` and `/` first: 2 + 12 − 3 = 11 |
| 14 | b | 7/2 is integer division = 3 in both cases; b = 3 converted to float = 3.0 |
| 15 | a | C99 truncates toward zero: −7/3 = −2, so −7 − (−2 × 3) = −1 (sign follows the dividend) |
| 16 | d | `x = 5` assigns 5 and the condition value is 5 (true), so "Yes 5" |
| 17 | b | i = 1, 2, 4, 5, 7 added (3 and 6 skipped); at i = 8 break → 1+2+4+5+7 = 19 |
| 18 | c | Post-increment uses old a: b = 5 × 2 = 10, then a = 6 |
| 19 | a | `count` is static, initialised once and keeps its value: 1, 2, 3 |
| 20 | d | Pass-by-address: `*p` is `value`, so 5 + 10 = 15 |
| 21 | b | Pass-by-value swaps only the copies; a and b unchanged |
| 22 | c | Starts at case 2, prints B, falls through to case 3, prints C, then `break` |
| 23 | b | p points to arr[2] = 30; *(p + 1) = arr[3] = 40 |
| 24 | d | Total array bytes ÷ bytes per element = 10, whatever the size of int |
| 25 | a | 'A' (65) + 2 = 67 = 'C'; `%c` prints C, `%d` prints 67 |
| 26 | d | Prints on the way down (3 2 1), then on the way back up (1 2 3); n = 0 prints nothing |
| 27 | d | "Bank" + "BD" = "BankBD", length 6 |
| 28 | c | Partial initialisation zero-fills the remaining elements |
| 29 | a | i: 10→7→4→1→−2, loop runs 4 times; stops when i = −2 |
| 30 | a | do-while runs once before testing; 11 < 5 is false, so only "10" |

</details>
