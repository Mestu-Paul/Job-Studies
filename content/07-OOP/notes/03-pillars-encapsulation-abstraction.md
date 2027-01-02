# 03. Four Pillars, Encapsulation, Abstraction

## Understand first

### The four pillars

| Pillar | One line | Achieved by |
|---|---|---|
| **Encapsulation** | Bundle data and the methods that use it into one unit, and hide the data | Class + `private` fields + public methods |
| **Abstraction** | Show only what an object does, hide how it does it | Abstract classes, interfaces |
| **Inheritance** | A new class reuses and extends an existing class ("is-a") | `extends`, `:` in C++ (note 05) |
| **Polymorphism** | One interface, many forms: the same call behaves differently | Overloading, overriding (notes 06–08) |

Exam trap: **compilation, interpretation, recursion, modularity** are **not** pillars.
Code **reusability** is the benefit most tied to **inheritance**.

### Encapsulation

**Encapsulation** wraps data (fields) and the code that works on it (methods) into a single unit, the class, and controls access to the data from outside.

**Data hiding** is the part of encapsulation that makes fields `private`, so outside code can reach them only through public methods. Those methods can then check every change.

```java
class Account {
    private double balance;

    public double getBalance() { return balance; }

    public void withdraw(double amount) {
        if (amount <= 0 || amount > balance) {
            throw new IllegalArgumentException("Invalid amount");
        }
        balance -= amount;
    }
}
```

Nobody outside can write `acc.balance = -500;`. Every change goes through `withdraw()`, which enforces the rule.

- **Getter** (accessor): returns a field's value, `getBalance()`.
- **Setter** (mutator): changes a field's value, usually with checks, `setName(String n)`.
- A **read-only** class has getters but no setters. A fully **immutable** class has `private final` fields, no setters, and is often a `final` class (`String`, note 15).
- **Java Bean / POJO:** a class with private fields, a no-argument constructor and public getters/setters.

Benefits: control over data (validation), flexibility (internal representation can change without breaking callers), security, easier testing and maintenance.

### Abstraction

**Abstraction** shows only the essential features of an object and hides the implementation details. The user knows **what** it does, not **how**.

Example: an ATM shows "Withdraw", "Deposit", "Balance". The customer does not see how it talks to the core-banking server, checks the PIN or counts notes.

```java
interface Payment {
    void pay(double amount);
}

class CardPayment implements Payment {
    public void pay(double amount) {
        System.out.println("Charging card: " + amount);
    }
}
```

The caller depends only on `Payment.pay()`. How a card or mobile payment actually works is hidden.

- **Data abstraction:** hide how data is stored; expose operations (a `Stack` with `push`/`pop`, whether it is an array or a linked list inside).
- **Process (control) abstraction:** hide the steps of an operation behind a method name.
- Tools in Java: **abstract classes** (0–100% abstraction) and **interfaces** (traditionally 100%). See note 09.
- An **abstract data type (ADT)** is a type defined only by its operations (Stack, Queue, List).

### Encapsulation vs abstraction

| | Abstraction | Encapsulation |
|---|---|---|
| Hides | Complexity (**how** it works) | Data (the **internal state**) |
| Level | Design level | Implementation level |
| Focus | What the object does | How access to the data is controlled |
| Achieved by | Abstract class, interface | Class, access modifiers, getters/setters |
| ATM example | Simple menu of operations | Balance kept private inside the account |

They work together: abstraction decides what to show, encapsulation enforces the hiding.

## Revision sheet

| Term | Remember |
|---|---|
| 4 pillars | Encapsulation, Abstraction, Inheritance, Polymorphism ("A PIE") |
| Not a pillar | Compilation, interpretation, recursion |
| Reusability | Inheritance |
| Data hiding | `private` fields; part of encapsulation |
| Getter / setter | Accessor / mutator |
| Abstraction tools | Abstract class (partial), interface (full) |
| Abstraction = | Hide implementation, show functionality (**what**, not **how**) |
| Encapsulation = | Wrap data + methods, restrict direct access |
| ADT | Type defined by its operations, not its storage |

## Self-check (without looking)

- [ ] Name the four pillars and how each is achieved in Java.
- [ ] Which pillar gives code reusability?
- [ ] Write a class that hides its balance and allows only valid withdrawals.
- [ ] Give 4 differences between encapsulation and abstraction.
- [ ] Is "data hiding" the same as encapsulation?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 16–22
- [ ] Written: [written-01](../written/written-01.md) Q1, Q3

---

[← Constructor and Destructor](02-constructor-destructor.md) · [Index](../README.md) · [Access Modifiers →](04-access-modifiers.md)
