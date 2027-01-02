# 07. Polymorphism 2: Overriding and Dynamic Binding

## Understand first

### Method overriding

**Overriding** means a subclass gives its own body for a method it inherited, with the **same name and the same parameter list**. When the method is called, the version that runs depends on the **actual object**, not on the type of the reference. This is decided at **run time**.

```java
class Account {
    double interest() { return 0; }
}
class Savings extends Account {
    @Override
    double interest() { return 5; }
}

Account acc = new Savings();
System.out.println(acc.interest());
```

Output: `5.0`. The reference type is `Account`, but the object is a `Savings`, so `Savings.interest()` runs.

This mechanism is called **dynamic method dispatch** (or dynamic/late binding): the JVM looks at the object's class at run time and calls that class's version.

### Overriding rules (Java)

1. Same method name and **same parameter list** (otherwise it is overloading).
2. Return type: the same, or a **subtype** of the parent's (a **covariant return type**, Java 5+). For primitives it must be exactly the same.
3. Access: the **same or wider**. `protected` → `public` is fine; `public` → `protected` is a compile error.
4. Checked exceptions: the overriding method may throw the same, narrower or **no** checked exceptions, but **not new or broader** ones. Unchecked exceptions are always allowed.
5. Cannot override:
   - **`final`** methods (compile error),
   - **`static`** methods (they are hidden instead, see below),
   - **`private`** methods (not inherited; a same-named method in the child is a new method),
   - **constructors** (not inherited).
6. `@Override` is optional but recommended: the compiler then reports an error if the method does not actually override anything (for example a typo in the name).
7. `super.method()` calls the parent's version from inside the child.

### Overloading vs overriding

| | Overloading | Overriding |
|---|---|---|
| Where | Same class (or inherited into it) | Parent and child class |
| Name | Same | Same |
| Parameters | **Must differ** | **Must be the same** |
| Return type | Anything | Same or covariant |
| Access | Anything | Same or wider |
| Binding | Compile time (static) | Run time (dynamic) |
| Polymorphism | Compile-time | Run-time |
| static / private / final | Can be overloaded | Cannot be overridden |
| Inheritance needed | No | Yes |

### Upcasting and downcasting

- **Upcasting:** treating a child object as its parent type: `Account acc = new Savings();`. Always safe, implicit.
- Through a parent reference you can call **only methods declared in the parent**. `acc.addInterest()` (a child-only method) is a **compile error**, even though the object has it.
- **Downcasting:** converting a parent reference back to the child type: `Savings s = (Savings) acc;`. Needs an **explicit cast**. If the object is not really a `Savings`, it throws **`ClassCastException`** at run time.
- **`instanceof`** checks the type first: `if (acc instanceof Savings) { ... }`. Java 16+: `if (acc instanceof Savings s) { s.addInterest(); }`.

### Method hiding (static methods)

A `static` method with the same signature in the child **hides** the parent's. Static methods belong to the class, so the call is chosen by the **reference type** at compile time.

```java
class Parent {
    static void who()  { System.out.println("Parent static"); }
    void show()        { System.out.println("Parent show"); }
}
class Child extends Parent {
    static void who()  { System.out.println("Child static"); }
    void show()        { System.out.println("Child show"); }
}

Parent p = new Child();
p.who();
p.show();
```

Output:
```
Parent static
Child show
```

- A static method cannot hide an instance method, and an instance method cannot override a static method: both are compile errors.

### Fields are not polymorphic (field hiding)

A field with the same name in the child **hides** the parent's field. Field access uses the **reference type**.

```java
class Parent { int x = 10; int getX() { return x; } }
class Child extends Parent { int x = 20; int getX() { return x; } }

Parent p = new Child();
System.out.println(p.x + " " + p.getX());
```

Output: `10 20`. The field comes from the reference type; the method from the object type.

### Trap: overridden method called from a parent constructor

In Java, if the parent's constructor calls an overridden method, the **child's** version runs, **before** the child's fields are initialized.

```java
class Parent {
    Parent() { print(); }
    void print() { System.out.println("Parent"); }
}
class Child extends Parent {
    int value = 5;
    void print() { System.out.println("Child " + value); }
}

new Child();
```

Output: `Child 0`. `value` is still 0 because the child's field initializers run after the parent constructor. (In C++ the opposite happens: the base version runs, note 08.)

### Which methods are virtual?

- **Java:** every non-static, non-private, non-final instance method is **virtual by default**.
- **C++:** only methods marked **`virtual`** are dynamically bound (note 08).
- **C#:** like C++: needs `virtual` in the parent and `override` in the child.

## Revision sheet

| Item | Remember |
|---|---|
| Overriding = | Same name + same parameters, in a subclass |
| Decided | Run time, by the **object** type |
| Return type | Same or covariant (subtype) |
| Access | Same or **wider** |
| Checked exceptions | Same, narrower, or none |
| Can't override | final, static (hidden), private, constructors |
| `Parent p = new Child()` | Instance method → Child's; static method → Parent's; field → Parent's |
| Calling child-only method via `p` | Compile error |
| Bad downcast | `ClassCastException` (run time) |
| Parent constructor calls overridden method | Java runs child's version with default field values |
| Java methods | Virtual by default |

## Self-check (without looking)

- [ ] Write 6 differences between overloading and overriding.
- [ ] What is a covariant return type?
- [ ] Can an overriding method throw `Exception` if the parent's throws `IOException`?
- [ ] `Parent p = new Child();`: which `static` method runs? Which field is read?
- [ ] When does `ClassCastException` happen?
- [ ] Why does `new Child()` print `Child 0` in the constructor trap?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 9–19
- [ ] Written: [written-01](../written/written-01.md) Q6

---

[← Polymorphism 1: Overloading and Static Binding](06-overloading-static-binding.md) · [Index](../README.md) · [Virtual Functions in C++ →](08-virtual-functions-cpp.md)
