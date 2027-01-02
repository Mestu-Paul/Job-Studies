# 05. Inheritance and Class Relationships

## Understand first

**Inheritance** lets a new class (**subclass**, child, derived class) take the fields and methods of an existing class (**superclass**, parent, base class) and add or change behaviour. It models an **"is-a"** relationship: a `SavingsAccount` **is an** `Account`.

```java
class Account {
    protected double balance;
    void deposit(double amount) { balance += amount; }
}

class SavingsAccount extends Account {
    double interestRate;
    void addInterest() { balance += balance * interestRate; }
}
```

`SavingsAccount` gets `balance` and `deposit()` for free (**reusability**) and adds `addInterest()` (**extensibility**).

Syntax: Java `class B extends A`; C++ `class B : public A`; Python `class B(A):`; C# `class B : A`.

### What is and isn't inherited (Java)

- Inherited: public and protected fields and methods (and default ones within the same package).
- **Private members:** exist inside the child object but are **not accessible** by name in the child.
- **Constructors are not inherited.** The child's constructor calls the parent's with `super(...)`, and the **parent part is built first** (note 02).
- **Static methods** are inherited for calling, but are **hidden**, not overridden (note 07).
- Every Java class that extends nothing extends **`java.lang.Object`** automatically, the root of all classes.
- A `final` class cannot be extended (`String`, `Integer`, `Math`).

### Types of inheritance

| Type | Shape | Example |
|---|---|---|
| **Single** | A → B | `SavingsAccount extends Account` |
| **Multilevel** | A → B → C | `Account` → `SavingsAccount` → `StudentSavingsAccount` |
| **Hierarchical** | A → B, A → C | `Savings` and `Current` both extend `Account` |
| **Multiple** | A, B → C | C has two parents |
| **Hybrid** | A mix, often containing multiple | Diamond (below) |

| Language | Supports |
|---|---|
| **Java / C#** | Single, multilevel, hierarchical with classes. **Multiple and hybrid only through interfaces** (`implements I1, I2`) |
| **C++** | All five |
| **Python** | All five; uses **MRO** (method resolution order, C3 linearization) |

### The diamond problem

```
      A          A has show()
     / \
    B   C        both override show()
     \ /
      D          D extends B and C
```

Two problems: `D` gets **two copies** of A's fields (one through B, one through C), and a call `d.show()` is **ambiguous** (B's or C's?).

- **Java** avoids it by allowing only **one parent class**. With interfaces, if two interfaces give the same `default` method, the class **must override** it, and may pick one with `B.super.show()`.
- **C++** solves it with **virtual inheritance**: `class B : virtual public A` and `class C : virtual public A`. Then D holds **one shared** A. The most-derived class (D) calls A's constructor directly.
- **Python** follows the MRO: `D(B, C)` searches D, B, C, A in that order.

Why Java left out multiple class inheritance: simpler language, no diamond ambiguity, no duplicate state.

### Method overriding in short

A subclass can give its own version of an inherited method (same name, same parameters). Which version runs is decided by the **object's actual type** at run time (note 07). `super.method()` calls the parent's version.

### Class relationships ("is-a" vs "has-a")

| Relationship | Meaning | Lifetime | UML line | Example |
|---|---|---|---|---|
| **Generalization** (inheritance) | is-a | – | Solid line, hollow triangle at parent | `SavingsAccount` → `Account` |
| **Realization** | Class implements an interface | – | **Dashed** line, hollow triangle | `CardPayment` ⇢ `Payment` |
| **Association** | Uses / knows about; objects are independent | Independent | Solid line (arrow for direction) | Customer — Bank |
| **Aggregation** | **Weak has-a**: whole contains parts, but parts can exist alone | Independent | Hollow (empty) diamond at the whole | Department ◇— Teacher |
| **Composition** | **Strong has-a**: part belongs to one whole and dies with it | Dependent | **Filled** diamond at the whole | House ◆— Room |
| **Dependency** | Uses another class briefly (parameter, local variable) | Temporary | Dashed arrow | `ReportPrinter` ⇢ `Printer` |

Strength order: dependency < association < aggregation < composition < inheritance.

#### Code for each relationship (Java)

These examples use the classes from the table. In code, the relationships differ mainly in where the other object comes from and how long the class keeps it.

**1. Generalization (is-a).** The child class `extends` the parent, so it inherits the parent's fields and methods.

```java
class Account {
    protected double balance;
    void deposit(double amount) { balance += amount; }
}

class SavingsAccount extends Account {      // SavingsAccount IS AN Account
    void addInterest() { balance += balance * 0.05; }
}

SavingsAccount s = new SavingsAccount();
s.deposit(1000);       // inherited from Account
s.addInterest();       // its own method
Account a = s;         // allowed: every SavingsAccount is an Account
```

**2. Realization (implements an interface).** The interface only lists method names. The class must write the body of every method in it.

```java
interface Payment {
    void pay(double amount);             // no body
}

class CardPayment implements Payment {   // CardPayment "realizes" Payment
    public void pay(double amount) {
        System.out.println("Paid " + amount + " by card");
    }
}

Payment p = new CardPayment();
p.pay(500);
```

**3. Association (knows about / uses).** Both classes are created separately. One keeps a reference to the other, but neither owns the other, and either can exist without the other.

```java
class Bank {
    String name;
    Bank(String name) { this.name = name; }
}

class Customer {
    String name;
    Bank bank;                            // Customer knows its Bank
    Customer(String name, Bank bank) { this.name = name; this.bank = bank; }
}

Bank sonali = new Bank("Sonali");
Customer c1 = new Customer("Rahim", sonali);
Customer c2 = new Customer("Karim", sonali);   // many customers, one bank
```

**4. Aggregation (weak has-a).** The whole holds a list of parts, but the parts are **created outside** and passed in. If the whole is deleted, the parts still exist.

```java
class Teacher {
    String name;
    Teacher(String name) { this.name = name; }
}

class Department {
    List<Teacher> teachers = new ArrayList<>();
    void addTeacher(Teacher t) { teachers.add(t); }    // part comes from outside
}

Teacher t = new Teacher("Dr. Hasan");      // exists on its own
Department cse = new Department();
cse.addTeacher(t);
cse = null;                                 // department gone...
System.out.println(t.name);                 // ...teacher still exists: "Dr. Hasan"
```

**5. Composition (strong has-a).** The whole **creates its parts itself**, usually in its constructor, and never gives them out. Nobody else holds a reference to them, so when the whole is garbage-collected, its parts go with it.

```java
class Room {
    String name;
    Room(String name) { this.name = name; }
}

class House {
    private final List<Room> rooms = new ArrayList<>();
    House() {
        rooms.add(new Room("Bedroom"));     // parts created inside the whole
        rooms.add(new Room("Kitchen"));
    }
}

House h = new House();   // rooms are born with the house
h = null;                // house gone, its rooms can't be reached: they die with it
```

**6. Dependency (uses briefly).** The class uses the other one only inside a method, as a parameter or a local variable. It does **not** store it in a field, so the link ends when the method returns.

```java
class Printer {
    void print(String text) { System.out.println(text); }
}

class ReportPrinter {
    void printReport(Printer printer) {     // used only as a parameter
        printer.print("Monthly report");
    }                                        // no field keeps the Printer
}

new ReportPrinter().printReport(new Printer());
```

How to tell them apart in code:
- `extends` means generalization; `implements` means realization.
- A **field** that refers to another object means association, aggregation or composition.
  - Object **passed in** from outside, and the class doesn't own it: association.
  - Object passed in, and the class holds it as a part (whole–part): aggregation.
  - Object **created inside** the class (usually `new` in the constructor) and kept private: composition.
- No field, only a parameter or a local variable: dependency.

**Composition over inheritance:** prefer building a class from other objects (has-a) instead of extending one (is-a) when the relationship is not truly is-a. Composition is more flexible (parts can be swapped at run time) and avoids fragile deep hierarchies. Inheritance creates **tight coupling** between parent and child.

## Revision sheet

| Item | Remember |
|---|---|
| Inheritance models | is-a |
| Main benefit | Code reusability (also extensibility) |
| Java keyword | `extends` (class), `implements` (interface) |
| Root class in Java | `java.lang.Object` |
| Not inherited | Constructors; private members are not accessible |
| Java doesn't support | **Multiple inheritance of classes** (and so hybrid) |
| Java gets multiple through | Interfaces |
| Diamond fix in C++ | `virtual` inheritance |
| Diamond fix in Java (default methods) | Class must override; `X.super.m()` |
| Aggregation vs composition | Weak (part survives) vs strong (part dies with whole) |
| UML hollow / filled diamond | Aggregation / composition |
| UML hollow triangle | Inheritance (solid line) / realization (dashed) |

## Self-check (without looking)

- [ ] Name the 5 types of inheritance; which ones Java classes support.
- [ ] Draw the diamond problem; give both problems it causes.
- [ ] How does C++ fix it? How does Java avoid it?
- [ ] Is a private field part of a child object? Can the child use it by name?
- [ ] Aggregation or composition: Library–Book? Human–Heart? Car–Driver?
- [ ] Why "composition over inheritance"?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 29–35
- [ ] Written: [written-01](../written/written-01.md) Q5

---

[← Access Modifiers](04-access-modifiers.md) · [Index](../README.md) · [Polymorphism 1: Overloading and Static Binding →](06-overloading-static-binding.md)
