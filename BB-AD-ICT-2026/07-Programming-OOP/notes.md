# Programming & OOP — Notes

> **OOP has moved** to [content/07-OOP](../../content/07-OOP/README.md): 20 notes, 5 MCQ sets, written practice. Sections 7, 8, 10, 11 and 12 below are the old short version. This file stays for C, Python and language-translation basics.

## What recent exams ask

- C basics: valid identifiers, data types and their sizes, `%` operator rules, operator precedence, pre/post `++`/`--`, integer division, `;` terminator, `=` vs `==`, `printf` format specifiers.
- Storage classes: `static` keeps its value between calls, `extern`, `auto`, `register`.
- Loops: `do-while` runs at least once (exit-controlled), `break` vs `continue`, `switch` fall-through.
- **"Find the output" snippets** (C, C++, Java, Python): pointers and pass-by-address, `if` with an assignment inside, loop counters with `continue`, recursion print order, string functions, arrays, `sizeof`, char arithmetic.
- Dynamic memory (`malloc`/`calloc`/`realloc`/`free`) and file I/O (`fopen`, `fputc`, `fgetc` ...).
- C++: `cout`, references, constructors/destructors, virtual functions, compile-time vs run-time polymorphism, operator overloading rules, access specifiers.
- Java: classes/objects, inheritance, overloading vs overriding vs hiding (static methods), abstract class vs interface, `final`, `static`, `super`, exceptions.
- Python: `def`, `range`, list/dict/tuple, indentation, slicing outputs.
- OOP pillars ("Compilation" is not one), access modifiers, SOLID with scenarios (e.g. an if-else chain edited for every new discount type breaks Open/Closed), design patterns (Singleton, Factory, Observer, Strategy, Adapter, Decorator, MVC).
- Compiled vs interpreted languages; HTML is a markup language, not a programming language.

---

## 1. C basics

### Identifiers
| Rule | Valid | Invalid |
|---|---|---|
| Letters, digits, `_` only | `total_2`, `_rate` | `total-2`, `net pay`, `amt$` (`$` is not standard) |
| Must not start with a digit | `a1` | `1a` |
| Must not be a keyword | `Int`, `integer` | `int`, `float`, `auto` |
| Case-sensitive | `Sum` ≠ `sum` | |

### Data types (typical sizes)
| Type | Typical size | `printf` | Note |
|---|---|---|---|
| `char` | **1 byte (guaranteed)** | `%c` (char), `%d` (code) | `'A'` = 65, `'a'` = 97, `'0'` = 48 |
| `short` | 2 | `%hd` | |
| `int` | 4 (2 in 16-bit Turbo C) | `%d` / `%i` | old question banks assume 2 |
| `long` | 4 (Windows) / 8 (64-bit Linux) | `%ld` | |
| `long long` | 8 | `%lld` | |
| `float` | 4 | `%f` | ~6–7 significant digits |
| `double` | 8 | `%f` (printf), `%lf` (scanf) | |
| pointer | 8 on 64-bit, 4 on 32-bit | `%p` | |
| `unsigned int` | 4 | `%u` | |
| string | – | `%s` | |
| hex / octal | – | `%x` `%X` / `%o` | |
| `size_t` (from `sizeof`) | – | `%zu` | |

`sizeof` is an **operator**, evaluated at compile time for normal types.

### Operators — precedence (high → low)
| Level | Operators | Associativity |
|---|---|---|
| 1 | `()` `[]` `->` `.` postfix `++ --` | L → R |
| 2 | unary `+ - ! ~` prefix `++ --` `*` (deref) `&` (address) `sizeof` cast | **R → L** |
| 3 | `* / %` | L → R |
| 4 | `+ -` | L → R |
| 5 | `<< >>` | L → R |
| 6 | `< <= > >=` | L → R |
| 7 | `== !=` | L → R |
| 8 | `&` → `^` → `\|` (bitwise) | L → R |
| 9 | `&&` then `\|\|` | L → R |
| 10 | `?:` | **R → L** |
| 11 | `= += -= ...` | **R → L** |
| 12 | `,` | L → R |

Remember: **arithmetic > relational > equality > logical > assignment**.

### Arithmetic traps
| Expression | Result | Why |
|---|---|---|
| `7 / 2` | `3` | int / int = int (truncates) |
| `7 / 2.0` | `3.5` | one operand double |
| `float f = 7 / 2;` | `3.0` | division done in int **before** assignment |
| `7 % 3` | `1` | |
| `-7 % 3` | `-1` | C99+: sign of result follows the **dividend** (left operand) |
| `7 % -3` | `1` | |
| `5.0 % 2` | compile error | `%` needs integer operands; use `fmod()` |
| `x = 5` in `if` | true (value 5) | assignment, not comparison |
| `x == 5` | 1 or 0 | comparison |

### `++` / `--`
| Code (a = 5) | Result |
|---|---|
| `b = a++;` | b = 5, a = 6 (use, then increment) |
| `b = ++a;` | b = 6, a = 6 (increment, then use) |
| `b = a-- * 2;` | b = 10, a = 4 |
| `i++ + ++i`, `a[i] = i++` | **undefined behaviour** — never a valid exam answer |

- Every statement ends with `;`. A stray `;` after `for(...)` or `if(...)` makes an **empty body**.
- `if (x = 0)` is always false; `if (x = 5)` is always true.

---

## 2. Storage classes

| Class | Scope | Lifetime | Default value | Remember |
|---|---|---|---|---|
| `auto` | block | until block ends | garbage | default for locals |
| `register` | block | until block ends | garbage | hint to keep in CPU register; **cannot take `&`** in C |
| `static` (local) | block | **whole program** | 0 | **retains value between calls**; initialised once |
| `static` (global/function) | file only | whole program | 0 | hides name from other files |
| `extern` | global | whole program | 0 | **declares** a variable defined elsewhere (another file); no new storage |

Globals and statics default to 0; locals (auto) hold garbage.

---

## 3. Control flow

| Loop | Type | Minimum runs |
|---|---|---|
| `for` | entry-controlled | 0 |
| `while` | entry-controlled | 0 |
| `do { } while (cond);` | **exit-controlled** | **1** (note the `;` after `while`) |

| Keyword | Effect |
|---|---|
| `break` | leaves the innermost loop or `switch` |
| `continue` | skips the rest of this iteration; in `for` the update (`i++`) still runs |
| `return` | leaves the function |
| `goto label` | jumps to a label in the same function |

**`switch` fall-through:** execution starts at the matching `case` and runs on through the following cases until a `break` or the end. `default` can be anywhere; it runs only if no case matches (or by fall-through).

---

## 4. Pointers, arrays, strings

| Concept | Rule |
|---|---|
| `int *p = &x;` | `p` holds the address, `*p` is the value |
| Pass-by-value | function gets a copy; the caller's variable does **not** change (classic broken `swap`) |
| Pass-by-address | `f(&x)` with `*p = ...` inside changes the caller's `x` |
| `arr` (array name) | address of `arr[0]`; `arr[i]` ≡ `*(arr + i)` |
| `p + 1` | moves by `sizeof(*p)` bytes, not 1 byte |
| `int a[5] = {1, 2};` | remaining elements = **0** |
| `int a[5];` (local) | garbage values |
| `int a[] = {1, 2, 3};` | size inferred = 3 |
| Element count | `sizeof(a) / sizeof(a[0])` (works only on the real array, not a pointer parameter) |
| `char s[] = "Bank";` | 5 bytes (4 chars + `'\0'`); `strlen` = 4, `sizeof` = 5 |

| `<string.h>` | Does |
|---|---|
| `strlen(s)` | length without `'\0'` |
| `strcpy(d, s)` | copy s into d |
| `strcat(d, s)` | append s to d |
| `strcmp(a, b)` | 0 if equal, <0 if a < b, >0 if a > b |
| `strrev(s)` | reverse (non-standard, Turbo C/MSVC) |
| `strupr` / `strlwr` | case change (non-standard) |

Char arithmetic: `'A' + 2` = 67 = `'C'`; `'a' - 'A'` = 32; `'7' - '0'` = 7.

---

## 5. Dynamic memory & file I/O

| Function | Does | Memory content |
|---|---|---|
| `malloc(bytes)` | allocates one block | garbage |
| `calloc(n, size)` | allocates n × size | **zero-filled** |
| `realloc(ptr, newsize)` | resizes an existing block (may move it) | old data kept |
| `free(ptr)` | releases the block | – |

- All return `void *`; return `NULL` on failure. Header `<stdlib.h>`.
- Forgetting `free` → **memory leak**. Using memory after `free` → **dangling pointer**.
- C++ uses `new` / `delete` (`new[]` / `delete[]`).

| File function | Does |
|---|---|
| `fopen(name, mode)` | opens; returns `FILE *` or `NULL` |
| `fclose(fp)` | closes |
| `fputc(ch, fp)` / `fgetc(fp)` | write / read **one character** (`fgetc` returns `EOF` at end) |
| `fputs` / `fgets` | write / read a string (line) |
| `fprintf` / `fscanf` | formatted write / read |
| `fwrite` / `fread` | binary blocks |
| `fseek` / `ftell` / `rewind` | move / report / reset file position |

Modes: `"r"` read (must exist) · `"w"` write (creates/truncates) · `"a"` append · `"r+"` read+write · add `b` for binary.

---

## 6. Tracing "find the output" — checklist

1. Write a table of every variable and update it line by line.
2. `a++` in an expression uses the **old** value.
3. Integer division truncates; `%` sign follows the left operand.
4. `if (x = ...)` assigns; the condition is the assigned value.
5. `switch` without `break` falls through.
6. `continue` in `for` still runs the update part.
7. Recursion: statements **before** the recursive call print on the way down, statements **after** print on the way back up (reverse order).
8. Pass-by-value never changes the caller; pass-by-address / C++ reference does.
9. Java `==` on objects compares references; `.equals()` compares content.
10. Python `//` floors (`-7 // 2 = -4`), C `/` truncates (`-7 / 2 = -3`).

---

## 7. C++

| Topic | Key facts |
|---|---|
| I/O | `cout` is an object of `ostream` (with `<<`); `cin` is an object of `istream` (with `>>`) |
| Reference | `int &r = x;` — an alias; must be initialised; cannot be reseated; changing `r` changes `x` |
| Default access | `class` → **private**; `struct` → **public** |
| Access specifiers | `private` (class + friends) · `protected` (class + derived classes + friends) · `public` (everywhere) |
| Constructor | same name as class, no return type, can be overloaded; types: default, parameterised, copy |
| Copy constructor | called by `Account b = a;`, pass-by-value, return-by-value. `b = a;` (both already exist) calls the **assignment operator** |
| Destructor | `~ClassName()`, no arguments, no return type, **cannot be overloaded**, can be virtual |
| Construction order | base → derived; destruction order is the reverse (derived → base) |
| `virtual` | call resolved at run time by the actual object type (via vtable) when called through a base pointer/reference |
| Non-virtual through base pointer | resolved by the **pointer type** |
| Pure virtual | `virtual void f() = 0;` → class becomes **abstract** (cannot be instantiated) |
| Virtual destructor | needed when deleting a derived object through a base pointer |
| `friend` | non-member function given access to private members |
| `this` | pointer to the current object |
| `inline` | request to expand at call site |
| Templates | generic programming (compile-time polymorphism) |

### Polymorphism
| Compile-time (static, early binding) | Run-time (dynamic, late binding) |
|---|---|
| Function overloading | Function overriding with `virtual` |
| Operator overloading | Calls through base pointer/reference |
| Templates | Abstract classes / interfaces |

### Operator overloading
| Rule | Operators |
|---|---|
| **Cannot** be overloaded | `::` `.` `.*` `?:` `sizeof` `typeid` (and the C++ cast keywords) |
| Must be **member** functions (no friend/global) | `=` `()` `[]` `->` |
| Usually friend/global | `<<` and `>>` with streams (left operand is `ostream`/`istream`) |
| Arity | member binary operator takes **1** parameter; friend/global binary takes **2** |
| Cannot | create new operators, change precedence/associativity, or change arity |

---

## 8. Java

| Topic | Key facts |
|---|---|
| Root class | every class extends `java.lang.Object` |
| Inheritance | `class B extends A` — **single** class inheritance only |
| Interfaces | `class C implements I1, I2` — multiple allowed; one interface can `extends` several interfaces |
| Interface fields | implicitly `public static final` (constants) |
| Interface methods | `public abstract` by default; Java 8+ also `default` and `static` methods; Java 9+ `private` |
| Abstract class | `abstract`; can have constructors, fields, concrete + abstract methods; cannot be instantiated |
| `final` | variable → constant (reassign = compile error); method → cannot be overridden; class → cannot be extended (`String` is final) |
| `static` | belongs to the class; shared by all objects; static method cannot use `this` |
| `super` | calls parent constructor (`super()` must be the first statement) or parent member (`super.show()`) |
| Constructor chaining | parent constructor always runs first (implicit `super()`) |
| `this` | current object; `this(...)` calls another constructor of the same class |
| Strings | `==` compares references; `.equals()` compares content; `String` is immutable |
| Primitive sizes | byte 1 · short 2 · int 4 · long 8 · float 4 · double 8 · **char 2** (Unicode) · boolean (true/false) |
| Compilation | `.java` → `javac` → **bytecode** `.class` → JVM (interpreter + JIT) |

### Overloading vs overriding vs hiding
| | Overloading | Overriding | Hiding |
|---|---|---|---|
| Where | same class (or subclass) | subclass | subclass |
| Signature | same name, **different parameters** | same name, **same parameters** | same signature, **static** methods |
| Bound | compile time | **run time** (object type) | compile time (**reference type**) |
| Return type | any | same or covariant | same |
| Access | any | cannot be more restrictive | – |

`Parent ref = new Child();` → `ref.instanceMethod()` runs **Child's**; `ref.staticMethod()` runs **Parent's**. Private, static and final methods are not overridden.

Overload resolution: exact match → widening (`int → long → float → double`) → boxing → varargs.

### Exceptions
| Item | Fact |
|---|---|
| Hierarchy | `Throwable` → `Error` and `Exception`; `RuntimeException` is under `Exception` |
| Checked (must catch or declare) | `IOException`, `FileNotFoundException`, `SQLException`, `ClassNotFoundException` |
| Unchecked (RuntimeException) | `ArithmeticException` (int ÷ 0), `NullPointerException`, `ArrayIndexOutOfBoundsException`, `NumberFormatException`, `ClassCastException` |
| `try`/`catch`/`finally` | `finally` runs whether or not an exception occurs |
| `throw` vs `throws` | `throw` raises one exception object; `throws` in a method header declares possible exceptions |
| Float ÷ 0 | `Infinity`, no exception |

---

## 9. Python

| Topic | Key facts |
|---|---|
| Function | `def name(params):` |
| Blocks | defined by **indentation** (no braces) |
| `range(start, stop, step)` | stop is **excluded**: `range(1, 10, 3)` → 1, 4, 7 |
| Division | `/` always float (`7/2 = 3.5`); `//` floor (`-7//2 = -4`); `%` sign follows divisor (`-7 % 3 = 2`); `**` power |
| Comments | `#` single line |
| Types | dynamically typed; everything is an object |

| Collection | Syntax | Mutable | Ordered | Duplicates |
|---|---|---|---|---|
| list | `[1, 2]` | yes | yes | yes |
| tuple | `(1, 2)` | **no** (item assignment → `TypeError`) | yes | yes |
| set | `{1, 2}` | yes | no | **no** |
| dict | `{"k": 1}` | yes | insertion order (3.7+) | unique keys |
| str | `"abc"` | **no** | yes | yes |

Slicing `s[start:stop:step]` — stop excluded; negative index counts from the end (`s[-1]` = last); `s[::-1]` reverses.
Assignment `b = a` for a list makes an **alias** (same object); use `a.copy()` or `a[:]` for a copy.

---

## 10. OOP pillars

| Pillar | Meaning | Mechanism |
|---|---|---|
| **Encapsulation** | bundle data + methods; hide internal state (data hiding) | `private` fields + public getters/setters (access modifiers) |
| **Abstraction** | show only essential features, hide implementation | abstract classes, interfaces |
| **Inheritance** | reuse and extend a parent class ("is-a") | `extends`, `:` in C++ |
| **Polymorphism** | one interface, many forms | overloading (compile time), overriding (run time) |

Not pillars: compilation, interpretation, recursion. Class = blueprint; object = instance. "Has-a" = composition/aggregation.

---

## 11. SOLID

| Letter | Principle | One-liner | Violation scenario |
|---|---|---|---|
| S | Single Responsibility | a class has one reason to change | `Invoice` computes totals, prints PDF and sends email |
| O | Open/Closed | open for extension, closed for modification | editing an if-else/switch chain every time a new discount or payment type is added |
| L | Liskov Substitution | a subclass must be usable wherever its parent is | `Square extends Rectangle` breaks code that sets width and height separately |
| I | Interface Segregation | many small client-specific interfaces over one fat interface | a simple printer forced to implement `scan()` and `fax()` |
| D | Dependency Inversion | depend on abstractions, not concrete classes | `OrderService` does `new MySQLRepository()` inside itself |

Fixes: OCP → polymorphism/Strategy; DIP → dependency injection.

---

## 12. Design patterns (GoF + MVC)

| Pattern | Category | Purpose | Banking example |
|---|---|---|---|
| Singleton | creational | exactly one instance, global access point | one configuration manager / logger |
| Factory Method | creational | create objects without naming the concrete class | `AccountFactory.create("savings")` |
| Abstract Factory | creational | families of related objects | UI widgets per OS |
| Builder | creational | step-by-step construction of complex objects | building a loan application |
| Prototype | creational | clone existing object | copying a template statement |
| Adapter | structural | convert one interface into another the client expects | wrap a legacy core-banking API |
| Decorator | structural | add responsibilities dynamically by wrapping | add SMS alert on top of email notifier |
| Facade | structural | one simple interface to a complex subsystem | `PaymentFacade.pay()` |
| Proxy | structural | placeholder controlling access | access-checked account proxy |
| Composite | structural | tree of objects treated uniformly | menu/sub-menu |
| Observer | behavioural | one-to-many: subject notifies subscribers on change | notify all subscribers when exchange rate changes |
| Strategy | behavioural | interchangeable algorithms chosen at run time | interest-calculation strategies |
| Command | behavioural | request as an object (undo, queue) | transaction commands |
| Template Method | behavioural | skeleton algorithm, subclasses fill steps | report generation |
| Iterator | behavioural | traverse a collection without exposing it | |
| State | behavioural | behaviour changes with internal state | card Active/Blocked |
| **MVC** | architectural | **Model** (data/logic) – **View** (UI) – **Controller** (handles input) | web banking app |

GoF = "Gang of Four" (23 patterns: 5 creational, 7 structural, 11 behavioural).

---

## 13. Language translation

| Translator | Does | Examples |
|---|---|---|
| Compiler | translates the **whole** program to machine code before running; reports errors after full scan; faster execution | C, C++, Go, Rust |
| Interpreter | translates and executes **line by line**; stops at first error; slower | Python, JavaScript, PHP, Ruby (classically) |
| Hybrid | compiled to bytecode, then interpreted/JIT | Java (JVM), C# (CLR) |
| Assembler | assembly → machine code | |
| Linker | joins object files and libraries into an executable | |
| Loader | loads the executable into memory | |

| Kind | Examples |
|---|---|
| Programming languages | C, C++, Java, Python, JavaScript |
| **Not** programming languages | **HTML** (markup), CSS (style sheet), XML (markup), JSON (data format) |
| Query language | SQL |
| Generations | 1GL machine · 2GL assembly · 3GL high-level (C, Java) · 4GL (SQL) · 5GL (Prolog, logic/AI) |
| Paradigms | procedural (C), object-oriented (Java, C++), functional (Haskell, Lisp), logic (Prolog) |

---

## Common traps

- `sizeof(char)` is always 1; `sizeof(int)` is implementation-defined.
- `'A'` is a char (65); `"A"` is a string of 2 bytes.
- `strlen("Bank") = 4`, `sizeof("Bank") = 5`.
- `int a[5] = {0};` sets all to 0; partial initialisation zero-fills the rest.
- C++ `struct` default access is public; `class` default is private.
- Destructors cannot be overloaded; constructors can.
- Java static methods are hidden, not overridden.
- Java interface variables are constants (`public static final`).
- Python tuple and str are immutable; list, dict, set are mutable.
- HTML is not a programming language. Compilation is not an OOP pillar.
