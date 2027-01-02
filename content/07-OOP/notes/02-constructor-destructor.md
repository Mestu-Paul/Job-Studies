# 02. Constructor and Destructor

## Understand first

### Constructor

A **constructor** is a special method that runs **automatically when an object is created**. Its job is to give the new object a valid starting state.

Rules (Java and C++):
- Same name as the class.
- **No return type, not even `void`.** In Java, `void Account() {}` compiles, but it is an ordinary method that happens to share the class name, not a constructor.
- Called once per object, by `new` (or, in C++, when a local object is declared).
- Can be **overloaded** (several constructors with different parameter lists).
- Can be `private` (used by Singleton, note 19).
- In Java a constructor cannot be `static`, `final`, `abstract` or `synchronized`. Constructors are **not inherited**, so they cannot be overridden.

```java
class Account {
    String accountNo;
    double balance;

    Account() {
        this("UNASSIGNED", 0);
    }

    Account(String accountNo, double balance) {
        this.accountNo = accountNo;
        this.balance = balance;
    }
}
```

### Types of constructor

| Type | What it is |
|---|---|
| **Default constructor** | Takes no arguments. If you write **no constructor at all**, the compiler adds an empty no-argument one. As soon as you write any constructor, the compiler adds nothing |
| **No-argument constructor** | One you write yourself that takes no arguments |
| **Parameterized constructor** | Takes arguments to set the fields |
| **Copy constructor** | Builds a new object from another object of the same class. C++ has it built in (note 11); Java has none, you write one by hand: `Account(Account other)` |

Trap: if a class defines only `Account(String no)`, then `new Account()` is a **compile error**, because no default constructor was added.

### Constructor overloading and chaining

- **Constructor overloading:** more than one constructor with different parameters (above).
- **Constructor chaining:** one constructor calls another.
  - `this(...)` calls another constructor of the **same** class.
  - `super(...)` calls a constructor of the **parent** class.
  - Either must be the **first statement**, so a constructor can have only one of them.
  - If you write neither, Java inserts `super();` automatically. If the parent has no no-argument constructor, that is a compile error.

### Order of initialization in Java

When `new Child()` runs for the first time:

1. **Static** blocks and static field initializers, **parent first, then child** (only once, when the class is loaded).
2. Parent's instance initializer blocks and field initializers, then the **parent constructor** body.
3. Child's instance initializer blocks and field initializers, then the **child constructor** body.

```java
class Parent {
    static { System.out.print("A "); }
    { System.out.print("B "); }
    Parent() { System.out.print("C "); }
}
class Child extends Parent {
    static { System.out.print("D "); }
    { System.out.print("E "); }
    Child() { System.out.print("F "); }
}
```

`new Child();` prints `A D B C E F`. A second `new Child();` prints only `B C E F`, because static blocks run once.

- **Static block** (`static { }`): runs once when the class is loaded.
- **Instance initializer block** (`{ }`): runs before the constructor body, every time an object is created.

### Destructor

A **destructor** runs **automatically when an object is destroyed**, to release resources (memory, files, connections).

C++:
- Name is `~` + class name: `~Account()`.
- No parameters, no return type, so it **cannot be overloaded**. One per class.
- Called when a local object goes out of scope, or on `delete` for an object made with `new`.
- **Order is the reverse of construction:** for a derived object, the derived destructor runs first, then the base destructor. Local objects are destroyed in reverse order of creation.
- Should be **virtual** in a base class used polymorphically (note 08).

```cpp
class File {
public:
    File()  { cout << "open ";  }
    ~File() { cout << "close "; }
};

int main() {
    File a, b;
}
```

Output: `open open close close` (b is closed first, then a).

Java:
- **Java has no destructor.** The **garbage collector** frees objects that are no longer reachable (note 14).
- `finalize()` was Java's hook before collection. It is unreliable (no guarantee when or if it runs) and is **deprecated since Java 9**. Close resources with `close()` and **try-with-resources** (note 12) instead.

Python: `__init__` is the constructor, `__del__` the finalizer.

### C++ extras

- **Member initializer list:** `Account(int b) : balance(b) { }`. It initializes members before the body runs. It is **required** for `const` members, reference members, members with no default constructor, and to pass arguments to a base-class constructor.
- `explicit` on a one-argument constructor stops it from being used for silent type conversion.
- Construction order in C++: **base class → member objects (in declaration order) → derived constructor body**. Destruction is the exact reverse.

## Revision sheet

| Item | Constructor | Destructor (C++) |
|---|---|---|
| Name | Class name | `~` + class name |
| Return type | None (not even void) | None |
| Parameters | Any | None |
| Overloading | Yes | **No** (one per class) |
| Inherited | No | No |
| Virtual (C++) | **No** | Yes (should be, in a polymorphic base) |
| Called | On object creation | When object goes out of scope or on `delete` |
| Order with inheritance | Base → derived | Derived → base |

| Java fact | Remember |
|---|---|
| Default constructor | Added only when the class has **no** constructor |
| `this(...)` / `super(...)` | First statement; only one of them |
| Implicit call | `super()` inserted if you write neither |
| Static block | Once, on class load |
| Instance block | Every object, before the constructor body |
| Destructor | None; GC + `close()`; `finalize()` deprecated |

## Self-check (without looking)

- [ ] What happens if you give a Java constructor a `void` return type?
- [ ] When does the compiler add a default constructor?
- [ ] Why can't a constructor call both `this()` and `super()`?
- [ ] Write the print order for `new Child()` with static and instance blocks.
- [ ] Why can't a C++ destructor be overloaded?
- [ ] When is a member initializer list required in C++?
- [ ] What does Java use instead of destructors?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 8–15
- [ ] Written: [written-01](../written/written-01.md) Q2

---

[← OOP Basics](01-oop-basics.md) · [Index](../README.md) · [Four Pillars, Encapsulation, Abstraction →](03-pillars-encapsulation-abstraction.md)
