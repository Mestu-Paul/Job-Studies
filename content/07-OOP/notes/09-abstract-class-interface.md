# 09. Abstract Class vs Interface

## Understand first

### Abstract class (Java)

An **abstract class** is a class declared with `abstract`. It is a partly finished class: it can hold shared fields and code, and leave some methods for subclasses to fill in.

```java
abstract class Account {
    protected double balance;

    Account(double balance) { this.balance = balance; }

    abstract double monthlyFee();

    void applyFee() { balance -= monthlyFee(); }
}

class Current extends Account {
    Current(double balance) { super(balance); }
    double monthlyFee() { return 100; }
}
```

- **Cannot be instantiated**: `new Account(500)` is a compile error. You can still write `Account a = new Current(500);`.
- An **abstract method** has no body and ends with `;`. Any class with an abstract method **must** be declared abstract.
- An abstract class may have **zero** abstract methods (to stop direct instantiation).
- It **can** have constructors (called through `super(...)` by subclasses), instance fields of any kind, concrete methods, static methods, even `main`.
- The first concrete subclass must implement **all** inherited abstract methods, or be abstract itself.
- Illegal combinations: `abstract final` (final can't be extended), `abstract static` method (static can't be overridden), `abstract private` method (private can't be overridden). Constructors can't be abstract.

### Interface (Java)

An **interface** is a **contract**: a list of methods a class promises to provide. It says what, not how.

```java
interface Transferable {
    double LIMIT = 500000;
    void transfer(String toAccount, double amount);

    default void showLimit() { System.out.println("Limit: " + LIMIT); }
    static boolean valid(double amount) { return amount > 0; }
}

class SavingsAccount implements Transferable {
    public void transfer(String toAccount, double amount) { }
}
```

- Methods without a body are **`public abstract`** by default.
- Fields are always **`public static final`** (constants). They must be initialized.
- **No constructors** and no instance fields, so an interface can't be instantiated.
- A class can **implement many** interfaces: `class A implements I1, I2`. An interface can **extend many** interfaces: `interface I3 extends I1, I2`.
- A class implementing an interface method must make it **`public`** (you cannot reduce access from public).
- How interfaces grew:
  - **Java 8:** `default` methods (with a body; lets old interfaces gain methods without breaking implementing classes) and `static` methods.
  - **Java 9:** `private` methods (helpers for default methods).
- Conflicts: if a class inherits the same method from a superclass and an interface default, the **class wins**. If two interfaces give the same default method, the class **must override** it and can choose with `I1.super.method()`.

Special interfaces:
- **Marker interface:** no methods at all; it just tags a class: `Serializable`, `Cloneable`, `Remote`.
- **Functional interface:** exactly **one abstract method**, so it can be implemented by a **lambda**: `Runnable` (`run`), `Callable` (`call`), `Comparator` (`compare`), `Predicate`, `Function`, `Consumer`, `Supplier`. Annotated `@FunctionalInterface` (optional).

```java
Runnable task = () -> System.out.println("Running");
```

### Comparison

| | Abstract class | Interface |
|---|---|---|
| Keyword | `abstract class`, used with `extends` | `interface`, used with `implements` |
| Instantiate | No | No |
| Methods | Abstract and concrete | Abstract; `default` and `static` (Java 8), `private` (Java 9) |
| Fields | Any (instance, static, final, non-final) | Only `public static final` constants |
| Constructor | Yes | No |
| Access of members | Any | `public` (except Java 9 private methods) |
| A class can extend / implement | **One** abstract class | **Many** interfaces |
| Abstraction | 0–100% | 100% (before Java 8) |
| Relationship | **is-a** with shared code and state | **can-do** capability / contract |
| Multiple inheritance | No | Yes |

**When to use which:**
- Use an **abstract class** when related classes share state and code (`Account` with `balance` and `applyFee()`).
- Use an **interface** to give unrelated classes a common capability (`Comparable`, `Transferable`, `Printable`), or when a class needs several types.

### C++ and C#

- **C++** has no `interface` keyword. An abstract class has at least one **pure virtual** function; a class with only pure virtual functions acts as an interface. C++ allows multiple inheritance of such classes (note 08).
- **C#** has both `abstract class` and `interface`, with the same single-class / many-interface rule as Java.

## Revision sheet

| Item | Remember |
|---|---|
| Abstract class instantiated? | Never; but references to it are fine |
| Abstract class has constructor? | **Yes** |
| Abstract class with 0 abstract methods | Allowed |
| Class with an abstract method | Must be abstract |
| `abstract` + `final` / `static` / `private` | Illegal |
| Interface methods default | `public abstract` |
| Interface fields | `public static final` |
| Interface constructor | **None** |
| Java 8 interface | `default` + `static` methods |
| Java 9 interface | `private` methods |
| Class extends / implements | One class, many interfaces |
| Interface extends | Many interfaces |
| Default method clash | Class must override; `I.super.m()` |
| Class vs default method | Class wins |
| Marker interface | No methods: Serializable, Cloneable |
| Functional interface | One abstract method; lambda target: Runnable, Comparator, Callable |

## Self-check (without looking)

- [ ] Give 8 differences between an abstract class and an interface.
- [ ] Can an abstract class have a constructor? Who calls it?
- [ ] What modifiers do interface fields have automatically?
- [ ] What did Java 8 and Java 9 add to interfaces, and why?
- [ ] Two interfaces have the same default method. What must the class do?
- [ ] Name 2 marker and 3 functional interfaces.

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 28–35
- [ ] Written: [written-01](../written/written-01.md) Q7

---

[← Virtual Functions in C++](08-virtual-functions-cpp.md) · [Index](../README.md) · [static, final, this, super →](10-static-final-this-super.md)
