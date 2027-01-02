# 19. Design Patterns

## Understand first

A **design pattern** is a proven, reusable solution to a common design problem. It is a template for how to arrange classes and objects, not finished code.

The classic catalogue is the book *Design Patterns: Elements of Reusable Object-Oriented Software* (1994) by the **Gang of Four (GoF)**: Erich Gamma, Richard Helm, Ralph Johnson and John Vlissides. It describes **23 patterns** in 3 groups:

| Group | Deals with | Count | Patterns |
|---|---|---|---|
| **Creational** | How objects are **created** | 5 | Singleton, Factory Method, Abstract Factory, Builder, Prototype |
| **Structural** | How classes and objects are **composed** into bigger structures | 7 | Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy |
| **Behavioural** | How objects **communicate** and share responsibility | 11 | Chain of Responsibility, Command, Interpreter, Iterator, Mediator, Memento, Observer, State, Strategy, Template Method, Visitor |

Memory aid for structural: "**ABCDFFP**". For creational: "**SFABP**".

### Singleton (creational)

Ensures a class has **only one instance** and gives a **global access point** to it. Uses: configuration, logger, connection pool manager, `Runtime.getRuntime()`.

Three ingredients: a **private constructor**, a **private static** field holding the instance, a **public static** `getInstance()` method.

```java
class AuditLogger {
    private static volatile AuditLogger instance;

    private AuditLogger() { }

    public static AuditLogger getInstance() {
        if (instance == null) {
            synchronized (AuditLogger.class) {
                if (instance == null) {
                    instance = new AuditLogger();
                }
            }
        }
        return instance;
    }
}
```

| Variant | How | Note |
|---|---|---|
| **Eager** | `private static final X INSTANCE = new X();` | Created at class load; thread-safe; created even if never used |
| **Lazy** | Create in `getInstance()` when first null | **Not thread-safe**: two threads can both see null |
| **Synchronized method** | `public static synchronized X getInstance()` | Thread-safe but locks on every call |
| **Double-checked locking** | Check, lock, check again (above); field must be **`volatile`** | Thread-safe, locks only on first creation |
| **Bill Pugh (holder class)** | A static inner class holds the instance; loaded on first use | Lazy and thread-safe without locks |
| **Enum** | `enum X { INSTANCE; }` | Simplest; safe against **reflection** and **serialization** (recommended by Joshua Bloch) |

A Singleton can be broken by **reflection** (calling the private constructor), **serialization** (deserializing makes a new object; fix with `readResolve()`), and **cloning**. Criticism: it is global state, hides dependencies and makes testing harder.

### Factory Method and Abstract Factory (creational)

**Factory (simple factory / factory method):** create objects **without the caller naming the concrete class**. The caller asks for a type; the factory decides which class to build.

```java
interface Account { double interestRate(); }
class SavingsAccount implements Account { public double interestRate() { return 0.06; } }
class CurrentAccount implements Account { public double interestRate() { return 0.0; } }

class AccountFactory {
    static Account create(String type) {
        return switch (type) {
            case "savings" -> new SavingsAccount();
            case "current" -> new CurrentAccount();
            default -> throw new IllegalArgumentException(type);
        };
    }
}
```

Strictly, the GoF **Factory Method** lets **subclasses** decide which class to create by overriding a creation method. Examples: `Calendar.getInstance()`, `NumberFormat.getInstance()`.

**Abstract Factory:** creates **families of related objects** without naming their classes. A `WindowsUIFactory` makes Windows buttons and checkboxes; a `MacUIFactory` makes Mac ones. Factory method = one product; abstract factory = a family of products, often built from several factory methods.

### Builder and Prototype (creational)

- **Builder:** constructs a complex object **step by step**, avoiding constructors with many parameters ("telescoping constructors"): `new LoanApplication.Builder().amount(500000).tenure(60).guarantor("Karim").build();`. Examples: `StringBuilder`, Lombok `@Builder`.
- **Prototype:** create new objects by **cloning** an existing one (`clone()`), useful when creation is expensive.

### Structural patterns

| Pattern | One line | Example |
|---|---|---|
| **Adapter** (wrapper) | Converts one interface into another the client expects, so incompatible classes work together | Wrap a legacy core-banking API so a new mobile app can call `getBalance()`; `InputStreamReader` adapts bytes to characters; `Arrays.asList` |
| **Bridge** | Separates an abstraction from its implementation so both can vary independently | `Notification` (abstraction) × `Sender` (SMS, email); JDBC API vs drivers |
| **Composite** | Treats a tree of objects and single objects the same way (part–whole) | Menu with sub-menus; folder with files; GUI containers |
| **Decorator** | Adds responsibilities to an object **dynamically** by wrapping it; an alternative to subclassing | `new BufferedReader(new FileReader(f))`; add SMS alert on top of an email notifier |
| **Facade** | One **simple interface** to a complex subsystem | `PaymentFacade.pay()` hiding fraud check, ledger, notification |
| **Flyweight** | Shares common state among many small objects to save memory | String pool, `Integer` cache (−128 to 127) |
| **Proxy** | A placeholder that **controls access** to another object (lazy loading, security, remote, caching) | Access-checked account proxy; Java RMI stubs; Spring AOP proxies; Hibernate lazy loading |

### Behavioural patterns

| Pattern | One line | Example |
|---|---|---|
| **Observer** (publish–subscribe) | One-to-many: when the **subject** changes, all registered **observers** are notified automatically | Exchange-rate service notifies all subscribed apps; GUI event listeners; MVC model → views |
| **Strategy** | A family of interchangeable **algorithms**, chosen at run time | Interest calculation: flat, reducing-balance, EMI; `Comparator` passed to `sort` |
| **Command** | Wraps a request as an **object**, so it can be queued, logged or undone | Transaction commands with undo; `Runnable` |
| **Template Method** | A base class defines the **skeleton** of an algorithm; subclasses fill in steps | Report generation; `HttpServlet.service()` calls `doGet`/`doPost` |
| **Iterator** | Traverse a collection without exposing its structure | `java.util.Iterator` |
| **State** | An object changes its behaviour when its internal **state** changes | Card: Active, Blocked, Expired |
| **Chain of Responsibility** | Pass a request along a chain of handlers until one handles it | Loan approval: officer → manager → director; servlet filters |
| **Mediator** | A central object handles communication between many objects, so they don't refer to each other | Chat room; air-traffic control |
| **Memento** | Capture and restore an object's earlier state without exposing its internals | Undo; form draft restore |
| **Visitor** | Add new operations to a set of classes without changing them | Tax calculation over different account types; compilers walking syntax trees |
| **Interpreter** | Represent a grammar and interpret sentences in it | Regular expressions, SQL parsers |

```java
interface RateListener { void onRateChange(double rate); }

class ExchangeRateService {
    private final List<RateListener> listeners = new ArrayList<>();
    void subscribe(RateListener listener) { listeners.add(listener); }
    void setRate(double rate) {
        for (RateListener listener : listeners) listener.onRateChange(rate);
    }
}
```

That is the Observer pattern: the service doesn't know who the listeners are, only that they implement `RateListener`.

### Easily confused pairs

| Pair | Difference |
|---|---|
| Strategy vs State | Strategy: the **client** picks the algorithm. State: the object **switches its own** behaviour as its state changes |
| Decorator vs Proxy | Decorator **adds behaviour**; Proxy **controls access** (same interface in both) |
| Adapter vs Facade | Adapter **converts** one interface to another; Facade **simplifies** a whole subsystem |
| Adapter vs Decorator | Adapter changes the interface; Decorator keeps the interface and adds behaviour |
| Factory Method vs Abstract Factory | One product via a method / a family of products via a factory object |
| Template Method vs Strategy | Inheritance (subclass fills steps) / composition (swap the whole algorithm) |

### Architectural patterns

- **MVC (Model–View–Controller):**
  - **Model:** data and business logic (account balance, transfer rules).
  - **View:** the user interface that displays the model.
  - **Controller:** receives user input, updates the model, and picks the view.
  - Benefit: **separation of concerns**; UI and logic can change independently, and several views can share one model. Used by Spring MVC, ASP.NET MVC, Django (called MVT), Ruby on Rails.
- **MVP (Model–View–Presenter):** the presenter holds all UI logic; the view is passive.
- **MVVM (Model–View–ViewModel):** the view binds to a view-model through **data binding** (Angular, WPF, Android Jetpack).
- **Layered (n-tier):** presentation → business → data access → database.
- **DAO / Repository:** hides database access behind an interface (`AccountRepository.findById()`).
- **Dependency Injection:** note 18.

### Anti-patterns

Common bad solutions: **God object** (one class does everything), **spaghetti code** (tangled control flow), **copy-paste programming**, **golden hammer** (one tool for every problem), **lava flow** (dead code nobody dares remove), Singleton overuse (global state).

## Revision sheet

| Item | Remember |
|---|---|
| GoF | Gamma, Helm, Johnson, Vlissides, 1994; **23 patterns** |
| Creational (5) | Singleton, Factory Method, Abstract Factory, Builder, Prototype |
| Structural (7) | Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy |
| Behavioural (11) | Chain of Resp., Command, Interpreter, Iterator, Mediator, Memento, Observer, State, Strategy, Template Method, Visitor |
| One instance, global access | Singleton (private constructor + static instance + static getter) |
| Thread-safe lazy Singleton | Double-checked locking with `volatile`, holder class, or enum |
| Create without naming class | Factory |
| Families of objects | Abstract Factory |
| Many optional parameters | Builder |
| Clone to create | Prototype |
| Incompatible interface | Adapter |
| Add behaviour at run time by wrapping | Decorator (Java I/O streams) |
| Simple front for a subsystem | Facade |
| Control access / placeholder | Proxy |
| Share objects to save memory | Flyweight |
| Tree, part–whole | Composite |
| One-to-many notify | Observer |
| Swap algorithm at run time | Strategy |
| Request as object, undo | Command |
| Skeleton in base class | Template Method |
| MVC | Model (data/logic), View (UI), Controller (input) |

## Self-check (without looking)

- [ ] Name the 3 GoF groups with the patterns in each (5, 7, 11).
- [ ] Write a thread-safe Singleton. Why is `volatile` needed in double-checked locking?
- [ ] Name 3 ways to break a Singleton, and the safest implementation.
- [ ] Factory Method vs Abstract Factory.
- [ ] Which pattern does `new BufferedReader(new FileReader(f))` use?
- [ ] Strategy vs State; Decorator vs Proxy; Adapter vs Facade.
- [ ] Explain MVC with a net-banking example.

## Practice

- [ ] MCQ: [set 5](../mcq-05.md) question 15–35
- [ ] Written: [written-01](../written/written-01.md) Q18, Q19

---

[← SOLID and Design Principles](18-solid-design-principles.md) · [Index](../README.md) · [Final Revision →](20-final-revision.md)
