# 18. SOLID and Design Principles

## Understand first

**SOLID** is five principles for object-oriented design, collected by **Robert C. Martin** ("Uncle Bob"); the acronym was coined by Michael Feathers. Their goal: code that is easy to change, extend and test.

### S: Single Responsibility Principle (SRP)

**"A class should have only one reason to change."** Each class does one job.

Violation: `Invoice` calculates the total, saves to the database, prints a PDF and emails the customer. A change in the PDF layout, the database or the email server all force edits to the same class.

Fix: `Invoice` (calculation), `InvoiceRepository` (saving), `InvoicePrinter` (PDF), `InvoiceMailer` (email).

### O: Open/Closed Principle (OCP)

**"Software entities should be open for extension but closed for modification"** (Bertrand Meyer). Add new behaviour by adding new code, not by editing tested code.

Violation:

```java
double discount(Customer c) {
    if (c.type.equals("REGULAR")) return 0.05;
    else if (c.type.equals("PREMIUM")) return 0.10;
    else if (c.type.equals("STAFF")) return 0.20;
    return 0;
}
```

Every new customer type means editing this method.

Fix with **polymorphism** (or the Strategy pattern):

```java
interface DiscountPolicy { double rate(); }
class RegularDiscount implements DiscountPolicy { public double rate() { return 0.05; } }
class StaffDiscount implements DiscountPolicy { public double rate() { return 0.20; } }
```

A new type is a new class; existing code is untouched.

### L: Liskov Substitution Principle (LSP)

**"Objects of a subclass must be usable wherever objects of the parent class are expected, without breaking the program"** (Barbara Liskov, 1987).

Classic violation: `Square extends Rectangle`. Code that does `r.setWidth(5); r.setHeight(4);` and expects area 20 gets 16 for a Square, because setting one side changes both.

Other signs: a subclass method that throws `UnsupportedOperationException`, or a `Bird` class with `fly()` extended by `Penguin`.

Rules: a subclass must not **strengthen preconditions** (demand more), **weaken postconditions** (promise less), or break the parent's **invariants**.

Fix: don't inherit when the is-a relationship isn't true in behaviour; use a common interface (`Shape`) instead.

### I: Interface Segregation Principle (ISP)

**"Clients should not be forced to depend on methods they do not use."** Prefer many small, focused interfaces over one **fat interface**.

Violation: `interface Machine { print(); scan(); fax(); }`. A `SimplePrinter` must implement `scan()` and `fax()` with empty bodies or exceptions.

Fix: `Printer`, `Scanner`, `Fax` interfaces; a multi-function device implements all three.

### D: Dependency Inversion Principle (DIP)

1. **High-level modules should not depend on low-level modules; both should depend on abstractions.**
2. **Abstractions should not depend on details; details should depend on abstractions.**

Violation:

```java
class LoanService {
    private MySQLLoanRepository repo = new MySQLLoanRepository();
}
```

`LoanService` is tied to MySQL; switching to Oracle or testing with a fake means editing it.

Fix: depend on an interface and receive the implementation from outside (**dependency injection**):

```java
class LoanService {
    private final LoanRepository repo;
    LoanService(LoanRepository repo) { this.repo = repo; }
}
```

**Dependency injection (DI)** supplies a class's dependencies from outside: through the **constructor** (preferred), a **setter**, or an interface method. **Inversion of Control (IoC):** the framework creates objects and calls your code, instead of your code controlling everything ("Don't call us, we'll call you"). Spring is an IoC/DI container.

DIP is the principle; DI is a technique to achieve it; IoC is the broader idea.

### Other design principles

| Principle | Meaning |
|---|---|
| **DRY** (Don't Repeat Yourself) | Every piece of knowledge has one place in the code. Opposite: WET ("write everything twice") |
| **KISS** (Keep It Simple, Stupid) | Prefer the simplest design that works |
| **YAGNI** (You Aren't Gonna Need It) | Don't build features until they're needed |
| **Law of Demeter** (principle of least knowledge) | Talk only to your immediate friends: avoid chains like `customer.getAccount().getBranch().getManager()` |
| **Composition over inheritance** | Prefer has-a to is-a when possible (note 05) |
| **Program to an interface, not an implementation** | Declare variables as `List`, not `ArrayList` |
| **Separation of concerns** | Each part handles one concern (UI, logic, data) |
| **Encapsulate what varies** | Isolate the parts likely to change behind an interface |
| **Tell, don't ask** | Tell an object to do the work rather than pulling its data out and deciding for it |

### Cohesion and coupling

- **Cohesion:** how closely the parts **inside** one module belong together. Aim for **high cohesion**.
  Types from worst to best: coincidental, logical, temporal, procedural, communicational, sequential, **functional** (best).
- **Coupling:** how much one module **depends on another**. Aim for **low (loose) coupling**.
  Types from worst to best: **content** (worst: one module changes another's internals), common (shared global data), external, control (passing flags), stamp (passing whole structures), **data** (best: passing only needed data).
- Goal: **high cohesion, low coupling.** SRP raises cohesion; DIP and interfaces lower coupling.

### GRASP (brief)

General Responsibility Assignment Software Patterns (Craig Larman): Information Expert, Creator, Controller, Low Coupling, High Cohesion, Polymorphism, Pure Fabrication, Indirection, Protected Variations.

## Revision sheet

| Letter | Principle | Smell (violation) | Fix |
|---|---|---|---|
| S | Single Responsibility: one reason to change | "God class" doing calculation + DB + PDF + email | Split classes |
| O | Open/Closed: open to extension, closed to modification | if-else/switch on type edited for every new type | Polymorphism, Strategy |
| L | Liskov Substitution: subclass usable as parent | Square/Rectangle; subclass throws "not supported" | Rethink hierarchy, common interface |
| I | Interface Segregation: no unused methods forced | Fat interface; empty method bodies | Small role interfaces |
| D | Dependency Inversion: depend on abstractions | `new MySQLRepository()` inside a service | Interface + dependency injection |

| Term | Remember |
|---|---|
| SOLID by | Robert C. Martin |
| OCP by | Bertrand Meyer |
| LSP by | Barbara Liskov (1987) |
| DI types | Constructor, setter, interface |
| IoC | Framework calls your code (Spring) |
| Goal | High cohesion, low coupling |
| Best cohesion / coupling | Functional / data |
| Worst cohesion / coupling | Coincidental / content |
| DRY, KISS, YAGNI | No duplication; simple; don't build early |
| Law of Demeter | No long call chains |

## Self-check (without looking)

- [ ] State each SOLID principle in one line and give a banking violation for each.
- [ ] Why does Square extending Rectangle break LSP?
- [ ] Rewrite a discount if-else chain so it follows OCP.
- [ ] DIP vs dependency injection vs IoC.
- [ ] Order the types of cohesion and coupling from worst to best.
- [ ] What do DRY, KISS and YAGNI stand for?

## Practice

- [ ] MCQ: [set 5](../mcq-05.md) question 1–14
- [ ] Written: [written-01](../written/written-01.md) Q17

---

[← Java Threads](17-java-threads.md) · [Index](../README.md) · [Design Patterns →](19-design-patterns.md)
