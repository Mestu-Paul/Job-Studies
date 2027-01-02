# 10. static, final, this, super

## Understand first

### `static`: belongs to the class

A `static` member belongs to the **class itself**, not to any one object. There is **one copy**, shared by all objects, and it exists even when no object has been created.

```java
class Account {
    static int count = 0;
    static final double MIN_BALANCE = 500;
    String accountNo;

    Account(String accountNo) {
        this.accountNo = accountNo;
        count++;
    }

    static int getCount() { return count; }
}
```

After `new Account("A1"); new Account("A2");`, `Account.count` is **2**: both objects increased the same variable.

| Use | Meaning |
|---|---|
| **Static variable** (class variable) | One copy for the class; all objects share it. Use: counters, constants, shared config |
| **Static method** | Called on the class: `Account.getCount()`, `Math.max()`. No object needed |
| **Static block** | `static { }` runs **once** when the class is loaded (note 02) |
| **Static nested class** | A class inside a class that doesn't need an outer object |
| **Static import** | `import static java.lang.Math.*;` then write `sqrt(x)` |

Rules for static methods:
- They **cannot use `this` or `super`** (there is no current object).
- They **cannot directly access instance** variables or instance methods. They can if they are given an object: `obj.field`.
- Instance methods **can** access static members.
- They can be **overloaded**, but **not overridden** (only hidden, note 07).
- `main` is static so the JVM can call it **without creating an object**.
- In Java, a **local** variable cannot be `static` (in C it can).
- Static variables get default values (0, null, false) like instance variables.

### Kinds of variables in Java

| | Local | Instance | Static |
|---|---|---|---|
| Declared | Inside a method/block | In the class, without `static` | In the class, with `static` |
| Copies | One per method call | One per object | One per class |
| Stored | Stack | Heap (inside the object) | With the class data |
| Default value | **None**: must be assigned before use (compile error otherwise) | 0 / null / false | 0 / null / false |
| Lifetime | Until the method/block ends | As long as the object | As long as the class is loaded |

### `final`: cannot be changed

| Applied to | Meaning |
|---|---|
| **Variable** | Can be assigned **only once** (a constant). Naming convention: `MAX_LIMIT` |
| **Method** | **Cannot be overridden** |
| **Class** | **Cannot be extended** (`String`, `Integer`, `Math`, `System`) |
| **Parameter** | Cannot be reassigned inside the method |

- A **blank final** variable is declared without a value and must be assigned **exactly once**: an instance one in every constructor (or an instance block), a static one in a static block.
- A **final reference** cannot point to another object, but the **object itself can still change**:

```java
final StringBuilder sb = new StringBuilder("A");
sb.append("B");
sb = new StringBuilder("C");
```

The `append` is fine (`sb` is now "AB"); the last line is a compile error.

- `static final` = a class-level constant.
- `final` + `abstract` together is illegal. A constructor cannot be `final`.
- `final` methods are bound at compile time (the compiler knows no override exists).

### `final` vs `finally` vs `finalize`

| | What it is |
|---|---|
| `final` | Keyword: constant variable, non-overridable method, non-extendable class |
| `finally` | Block after `try`/`catch` that **always runs** (note 12) |
| `finalize()` | Method of `Object` called by GC before collecting an object; deprecated since Java 9 |

### `this`: the current object

`this` is a reference to the object whose method or constructor is running.

1. **Separate a field from a parameter with the same name:** `this.balance = balance;`
2. **Call another constructor** of the same class: `this(...)`, first statement only (note 02).
3. **Pass the current object** to another method: `bank.register(this);`
4. **Return the current object**, for method chaining: `return this;` → `acc.deposit(100).withdraw(50);`
5. **Call another method** of the same object: `this.validate();` (the `this.` is optional).

`this` cannot be used in a static method or a static block.

### `super`: the parent part

1. **Call the parent constructor:** `super(...)`, first statement only; inserted automatically as `super()` if you write nothing.
2. **Call the parent's version of an overridden method:** `super.interest()`.
3. **Access a parent field hidden by a child field:** `super.x`.

```java
class Savings extends Account {
    double interest() {
        return super.interest() + 2;
    }
}
```

`super` cannot be used in a static context either. `super.super.method()` is **not allowed**.

### C++ equivalents

- `this` is a **pointer** in C++: `this->balance = balance;` (Java: a reference, `this.`).
- C++ has no `super`; call the base class by name: `Base::show();`.
- `static` data member: declared in the class, **defined once outside** it: `int Account::count = 0;` (or `inline static` in C++17). Static member functions have no `this` and access only static members.
- `const` plays the role of Java's `final` for variables. A **`const` member function** (`int get() const;`) promises not to change the object; it can be called on `const` objects. A member marked **`mutable`** can still change inside a const function.
- `final` in C++11 stops overriding or inheritance (note 08).

## Revision sheet

| Item | Remember |
|---|---|
| static variable | One copy per class, shared |
| static method | No `this`/`super`; no direct access to instance members |
| static overridden? | No; hidden. Overloaded? Yes |
| Why is main static | JVM calls it without an object |
| Local variable default | None; use before assignment = compile error |
| final variable / method / class | Assign once / no override / no subclass |
| Blank final | Must be assigned once, in constructor (instance) or static block (static) |
| final reference | Can't re-point; object can still change |
| final / finally / finalize | Keyword / always-run block / deprecated GC hook |
| `this` uses | Field vs parameter, `this()`, pass self, return self, call own method |
| `super` uses | `super()`, `super.method()`, `super.field` |
| `this()` and `super()` | First statement; not both |
| C++ `this` | Pointer (`this->`) |
| C++ static data member | Defined outside the class |
| C++ const member function | Can't modify members (except `mutable`) |

## Self-check (without looking)

- [ ] Why can't a static method use `this`?
- [ ] 3 objects of `Account` are created; what is `count`?
- [ ] Can a static method be overridden? Overloaded?
- [ ] Give the 4 uses of `final`.
- [ ] A `final List` reference: can you add items to the list?
- [ ] List 5 uses of `this` and 3 of `super`.
- [ ] Difference between final, finally and finalize.

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 1–9
- [ ] Written: [written-01](../written/written-01.md) Q9

---

[← Abstract Class vs Interface](09-abstract-class-interface.md) · [Index](../README.md) · [Copy, Friend, Operator Overloading (C++) →](11-copy-friend-operator-overloading.md)
